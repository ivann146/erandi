"""Resumen semanal: quién ganó la semana, por qué, noticias clave, operaciones y salud del sistema.

Lo usan la corrida del viernes (que lo guarda en reportes/semana_AAAA-MM-DD.md) y la interfaz.
"""
from datetime import timedelta

import pandas as pd

import config as C
from estrategias import _a_fecha


NOMBRES_CARTERAS = {"noticias_ia": "🤖 IA con noticias", "macro": "🌎 Wall Street + macro",
                    "ml": "🧠 Machine learning", "ml_noticias": "🧠🤖 Machine learning + noticias",
                    "momentum": "📈 Momentum", "indice": "🧺 Índice"}


def nombre_emisora(t):
    if t == "MERCADO":
        return "Mercado en general"
    if t in C.EMISORAS:
        return C.EMISORAS[t][0]
    return C.EMISORAS_ANTERIORES.get(t, t)


def semanas_disponibles(historial):
    """Viernes (o último día hábil) de cada semana con datos, de la más reciente a la más antigua."""
    if historial.empty:
        return []
    f = pd.to_datetime(historial["fecha"]).drop_duplicates().sort_values()
    return list(f.groupby(f.dt.to_period("W-SUN")).max().sort_values(ascending=False).dt.date)


def calcular(historial, operaciones, evaluaciones, precios, fin, corridas=None, nombres=None):
    """Calcula el resumen de la semana (lunes a viernes) que termina en `fin`."""
    nombres = nombres or NOMBRES_CARTERAS
    fin = pd.Timestamp(fin)
    inicio = fin - timedelta(days=fin.weekday())
    h = historial.assign(fecha=pd.to_datetime(historial["fecha"]), valor=pd.to_numeric(historial["valor"]))
    r = {"inicio": inicio.date(), "fin": fin.date()}

    # 1) Carteras: rendimiento de la semana y total.
    filas = []
    for cartera, g in h.groupby("cartera"):
        g = g.sort_values("fecha")
        en_semana = g[(g["fecha"] >= inicio) & (g["fecha"] <= fin)]
        if en_semana.empty:
            continue
        antes = g[g["fecha"] < inicio]
        base = antes["valor"].iloc[-1] if not antes.empty else C.CAPITAL_INICIAL
        final = en_semana["valor"].iloc[-1]
        filas.append({"cartera": cartera, "nombre": nombres.get(cartera, cartera), "valor": final,
                      "semana": final / base - 1, "total": final / C.CAPITAL_INICIAL - 1,
                      "empezo_esta_semana": antes.empty})
    r["carteras"] = pd.DataFrame(filas).sort_values("semana", ascending=False) if filas else pd.DataFrame()

    # IPC de la semana.
    r["ipc"] = None
    if not precios.empty and C.INDICE in precios:
        ipc = precios[C.INDICE].dropna()
        antes, dentro = ipc[ipc.index < inicio], ipc[(ipc.index >= inicio) & (ipc.index <= fin)]
        if not antes.empty and not dentro.empty:
            r["ipc"] = dentro.iloc[-1] / antes.iloc[-1] - 1

    # 2) Acciones del IPC que más subieron y bajaron.
    r["acciones"] = pd.DataFrame()
    if not precios.empty:
        cols = [t for t in C.EMISORAS if t in precios]
        antes, dentro = precios.loc[precios.index < inicio, cols], precios.loc[(precios.index >= inicio)
                                                                            & (precios.index <= fin), cols]
        if not antes.empty and not dentro.empty:
            cambio = (dentro.ffill().iloc[-1] / antes.ffill().iloc[-1] - 1).dropna().sort_values()
            r["acciones"] = cambio.rename("cambio").reset_index().rename(columns={"index": "ticker"})

    # 3) Operaciones y costos de la semana.
    r["operaciones"] = pd.DataFrame()
    r["emergencias"] = pd.DataFrame()
    if not operaciones.empty:
        o = operaciones.assign(fecha=pd.to_datetime(operaciones["fecha"]))
        o = o[(o["fecha"] >= inicio) & (o["fecha"] <= fin)]
        if not o.empty:
            o = o.assign(comision=pd.to_numeric(o["comision"]))
            r["operaciones"] = o.groupby("cartera").agg(operaciones=("ticker", "size"),
                                                         comisiones=("comision", "sum")).reset_index()
            r["emergencias"] = o[o["motivo"].astype(str).str.startswith("⚡")]

    # 4) Noticias más importantes de la semana.
    r["noticias"] = []
    if evaluaciones:
        lim_ini = pd.Timestamp(inicio.date()).tz_localize("UTC")
        lim_fin = lim_ini + timedelta(days=7)
        sem = [e for e in evaluaciones if lim_ini <= pd.Timestamp(_a_fecha(e["fecha"])) < lim_fin
               and int(e["impacto"]) != 0]
        sem.sort(key=lambda e: -abs(int(e["impacto"])) * float(e["confianza"]))
        vistos, top = set(), []
        for e in sem:  # una por título, para no repetir la misma noticia en varias emisoras
            if e["titulo"] not in vistos:
                vistos.add(e["titulo"])
                top.append(e)
            if len(top) == 8:
                break
        r["noticias"] = top
        r["n_noticias"] = len(sem)

    # 5) Salud del sistema en la semana.
    r["corridas"] = None
    if corridas is not None and not corridas.empty:
        c = corridas.copy()
        c["inicio_utc"] = pd.to_datetime(c["inicio_utc"], utc=True, format="mixed")
        dias = c["inicio_utc"].dt.tz_convert("America/Mexico_City").dt.tz_localize(None)
        c = c[(dias >= inicio) & (dias < inicio + timedelta(days=7))]
        if not c.empty:
            r["corridas"] = {"total": len(c), "fallas": int((c["estado"] == "error").sum())}
    return r


def a_markdown(r, nombres=None, carteras_actuales=None, precios=None):
    """Texto del resumen para guardarlo en reportes/ (y, más adelante, mandarlo por mensaje)."""
    L = [f"# 📅 Resumen semanal: {r['inicio']:%d/%m} al {r['fin']:%d/%m/%Y}", "",
         "> ⚠️ Simulación con **dinero ficticio**. No es una recomendación de inversión.", ""]
    cart = r["carteras"]
    if not cart.empty:
        gan, per = cart.iloc[0], cart.iloc[-1]
        L += ["## 🏆 La semana", "",
              f"- **Ganó:** {gan['nombre']} ({gan['semana']:+.2%})",
              f"- **Perdió más:** {per['nombre']} ({per['semana']:+.2%})"]
        if r["ipc"] is not None:
            L.append(f"- **IPC:** {r['ipc']:+.2%}")
        L += ["", "| Cartera | Semana | Desde el inicio | Valor |", "|---|---:|---:|---:|"]
        for _, f in cart.iterrows():
            nota = " *(empezó esta semana)*" if f["empezo_esta_semana"] else ""
            L.append(f"| {f['nombre']}{nota} | {f['semana']:+.2%} | {f['total']:+.2%} | ${f['valor']:,.0f} |")
        L.append("")
        if carteras_actuales and precios is not None and gan["cartera"] in carteras_actuales:
            L += [f"## 💡 ¿Qué tenía la ganadora?", ""]
            pos = carteras_actuales[gan["cartera"]]
            acc = r["acciones"].set_index("ticker")["cambio"] if not r["acciones"].empty else pd.Series(dtype=float)
            if not pos:
                L.append("Estaba en efectivo.")
            for t in sorted(pos, key=lambda t: -acc.get(t, 0)):
                L.append(f"- {nombre_emisora(t)}: {acc.get(t, float('nan')):+.2%} en la semana")
            L.append("")
    if not r["acciones"].empty:
        a = r["acciones"]
        L += ["## 📈 Acciones del IPC", "", "**Las que más subieron:** " + ", ".join(
            f"{nombre_emisora(t)} ({c:+.1%})" for t, c in a.iloc[::-1].head(5)[["ticker", "cambio"]].values),
              "", "**Las que más bajaron:** " + ", ".join(
            f"{nombre_emisora(t)} ({c:+.1%})" for t, c in a.head(5)[["ticker", "cambio"]].values), ""]
    if r["noticias"]:
        L += [f"## 📰 Noticias más importantes ({r.get('n_noticias', 0)} con impacto en la semana)", ""]
        for e in r["noticias"]:
            L.append(f"- **[{int(e['impacto']):+d}]** {nombre_emisora(e['ticker'])}: {e['titulo']}")
        L.append("")
    L += ["## 🔁 Operaciones", ""]
    if r["operaciones"].empty:
        L.append("Ninguna cartera operó esta semana.")
    else:
        for _, f in r["operaciones"].iterrows():
            L.append(f"- {(nombres or NOMBRES_CARTERAS).get(f['cartera'], f['cartera'])}: {int(f['operaciones'])} operaci{'ón' if int(f['operaciones']) == 1 else 'ones'}, "
                     f"${f['comisiones']:,.0f} en comisiones")
    if not r["emergencias"].empty:
        L += ["", "## ⚡ Movimientos de emergencia", ""]
        for _, o in r["emergencias"].iterrows():
            L.append(f"- {o['fecha']:%d/%m} {o['tipo']} {nombre_emisora(o['ticker'])}: {o['motivo']}")
    if r["corridas"]:
        c = r["corridas"]
        L += ["", "## 🩺 Sistema", "",
              (f"{c['total']} corridas automáticas, " if c["total"] != 1 else "1 corrida automática, ") + ("todas bien ✅" if not c["fallas"] else f"**{c['fallas']} con falla** ❌")]
    return "\n".join(L) + "\n"
