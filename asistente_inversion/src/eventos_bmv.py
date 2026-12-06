"""Eventos relevantes: los avisos oficiales que las emisoras publican en la bolsa.

Se leen del banco de información de BIVA, que publica los eventos de todas las
emisoras (también las que cotizan en la BMV). Es la fuente oficial y suele salir
antes que las noticias, que muchas veces solo repiten el aviso horas después.

Ojo: es la misma lista que usa la página de BIVA por dentro, no un servicio
pensado para programas. Si BIVA la cambia, esto falla y la corrida sigue con
Google Noticias (el error queda anotado en el Estado del sistema).
"""
import json
import re
import unicodedata
import urllib.request
from datetime import datetime, timedelta, timezone

URL_EVENTOS = "https://www.biva.mx/emisoras/banco-informacion?size={n}&page=0&tipoInformacion=8"
URL_DOCUMENTOS = "https://www.biva.mx"
FUENTE = "Evento relevante (BIVA)"

# Clave de pizarra en la bolsa de cada emisora (sin la serie).
CLAVES = {
    "AC.MX": "AC", "ALPEKA.MX": "ALPEK", "ALSEA.MX": "ALSEA", "AMXB.MX": "AMX", "ASURB.MX": "ASUR",
    "BBAJIOO.MX": "BBAJIO", "BIMBOA.MX": "BIMBO", "BOLSAA.MX": "BOLSA", "CEMEXCPO.MX": "CEMEX",
    "CHDRAUIB.MX": "CHDRAUI", "FEMSAUBD.MX": "FEMSA", "FUNO11.MX": "FUNO", "GAPB.MX": "GAP",
    "GCARSOA1.MX": "GCARSO", "GCC.MX": "GCC", "GENTERA.MX": "GENTERA", "GFINBURO.MX": "GFINBUR",
    "GFNORTEO.MX": "GFNORTE", "GMEXICOB.MX": "GMEXICO", "GRUMAB.MX": "GRUMA", "KIMBERA.MX": "KIMBER",
    "KOFUBL.MX": "KOF", "LABB.MX": "LAB", "LACOMERUBC.MX": "LACOMER", "LIVEPOLC-1.MX": "LIVEPOL",
    "MEGACPO.MX": "MEGA", "OMAB.MX": "OMA", "ORBIA.MX": "ORBIA", "PE&OLES.MX": "PE&OLES",
    "PINFRA.MX": "PINFRA", "Q.MX": "Q", "RA.MX": "R", "VOLARA.MX": "VOLAR", "VESTA.MX": "VESTA",
    "WALMEX.MX": "WALMEX",
    # Emisoras que salieron del IPC (por si alguna cartera aún las tiene).
    "CUERVO.MX": "CUERVO", "TLEVISACPO.MX": "TLEVISA",
}

# Avisos de trámite que casi nunca mueven el precio: no se mandan a la IA.
TRAMITES = [
    "auditor externo", "auditoria externa", "movimientos inusitados", "movimiento inusitado",
    "variacion en volumen", "aclaracion sobre el volumen", "llamada de capital", "convocatoria",
    "art. 19 cuae", "articulo 19", "formador de mercado", "suplemento informativo",
    "aviso al publico inversionista", "forma sd", "fines informativos",
]


def _normalizar(texto):
    texto = unicodedata.normalize("NFKD", texto or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"\s+", " ", texto).strip()


def es_tramite(titulo):
    t = _normalizar(titulo)
    return any(p in t for p in TRAMITES)


def hora_real(ms, ahora=None, archivos=""):
    """Hora de publicación en UTC.

    BIVA guarda la hora en formato de 12 horas sin AM/PM, así que la que da puede
    estar 12 horas atrasada. Por eso:
    1) Si el nombre del documento trae la marca de tiempo de cuando se subió
       (un número de 13 dígitos), usamos esa: es la hora exacta.
    2) Si no, tomamos la hora posible más reciente que no esté en el futuro.
       Como el sistema revisa cada hora, un evento nuevo se ve poco después de
       publicarse y esa elección casi siempre es la correcta.
    """
    ahora = ahora or datetime.now(timezone.utc)
    base = datetime.fromtimestamp(ms / 1000, timezone.utc)
    for marca in re.findall(r"_(\d{13})\.", archivos):
        exacta = datetime.fromtimestamp(int(marca) / 1000, timezone.utc)
        if base - timedelta(hours=1) <= exacta <= base + timedelta(hours=13):
            return exacta
    tarde = base + timedelta(hours=12)
    return tarde if tarde <= ahora + timedelta(minutes=10) else base


def _enlace(ev):
    """Liga al documento del aviso: de preferencia el PDF."""
    urls = [(a.get("url") or "").replace("{contexto_almacenaje}", "/storage") for a in ev.get("archivos") or []]
    urls.append(ev.get("nombreArchivo") or "")
    buenas = [u for u in urls if u.startswith("/") and "{" not in u]
    buenas.sort(key=lambda u: not u.lower().endswith(".pdf"))
    return URL_DOCUMENTOS + buenas[0] if buenas else ""


def eventos_relevantes(tickers, dias=2, cuantos=150, ahora=None):
    """Eventos relevantes recientes de las emisoras pedidas.

    Regresa {ticker: [noticia, ...]} con el mismo formato que buscar_noticias,
    y cuántos avisos de trámite se descartaron.
    """
    ahora = ahora or datetime.now(timezone.utc)
    req = urllib.request.Request(URL_EVENTOS.format(n=cuantos),
                                 headers={"User-Agent": "Mozilla/5.0 (asistente-inversion)"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        datos = json.load(resp)

    por_clave = {CLAVES[t]: t for t in tickers if t in CLAVES}
    limite = ahora - timedelta(days=dias)
    resultado, tramites = {}, 0
    for ev in datos.get("content", []):
        ticker = por_clave.get(ev.get("clave"))
        titulo = re.sub(r"\s+", " ", ev.get("tipoDocumento") or "").strip()
        if not ticker or not titulo or not ev.get("fechaPublicacion"):
            continue
        nombres = " ".join([ev.get("nombreArchivo") or ""] + [a.get("url") or "" for a in ev.get("archivos") or []])
        fecha = hora_real(ev["fechaPublicacion"], ahora, nombres)
        if fecha < limite:
            continue
        if es_tramite(titulo):
            tramites += 1
            continue
        resultado.setdefault(ticker, []).append({
            "id": f"biva-{ev.get('idDocumento') or ev.get('id')}",
            "fecha": fecha.isoformat(timespec="minutes"),
            "titulo": titulo,
            "fuente": FUENTE,
            "resumen": "Aviso oficial publicado por la emisora en la bolsa (evento relevante).",
            "enlace": _enlace(ev),
        })
    return resultado, tramites


def parecidas(a, b, minimo=0.6):
    """¿Dos titulares hablan de lo mismo? Compara las palabras importantes."""
    def palabras(t):
        return {p for p in re.findall(r"[a-z0-9]+", _normalizar(t)) if len(p) > 3}
    pa, pb = palabras(a), palabras(b)
    if not pa or not pb:
        return False
    return len(pa & pb) / min(len(pa), len(pb)) >= minimo
