"""Cartera de inversión con dinero ficticio.

Costos que se simulan:
- Comisión de la casa de bolsa (con IVA) en cada compra y venta.
- Deslizamiento: se compra un poco más caro y se vende un poco más barato que el precio visto.
- Impuesto (ISR) del 10% sobre la ganancia neta del año por vender acciones, como en México:
  las pérdidas del mismo año se restan de las ganancias. Mientras el año no termina, el impuesto
  queda "pendiente" y se descuenta del valor de la cartera; al cambiar de año se paga.
  (Simplificación: no se actualiza el costo por inflación ni se arrastran pérdidas a otros años.)
"""
import json
import math

try:
    import config as _C
    DESLIZAMIENTO, ISR = _C.DESLIZAMIENTO, _C.ISR_GANANCIAS
except (ImportError, AttributeError):  # pragma: no cover
    DESLIZAMIENTO, ISR = 0.0, 0.0


class Cartera:
    def __init__(self, nombre, efectivo, comision, deslizamiento=DESLIZAMIENTO, isr=ISR):
        self.nombre = nombre
        self.efectivo = float(efectivo)
        self.comision = comision
        self.deslizamiento = deslizamiento
        self.isr = isr
        self.posiciones = {}       # ticker -> número de acciones
        self.costos = {}           # ticker -> costo promedio por acción (incluye comisión de compra)
        self.comisiones_pagadas = 0.0
        self.deslizamiento_pagado = 0.0
        self.impuestos_pagados = 0.0
        self.anio = None           # año fiscal en curso
        self.ganancia_anio = 0.0   # ganancia neta realizada en el año (puede ser negativa)

    @property
    def impuesto_pendiente(self):
        return self.isr * max(0.0, self.ganancia_anio)

    def cambiar_anio(self, fecha):
        """Al empezar un año nuevo se paga el impuesto del anterior y se reinicia la cuenta."""
        anio = int(str(fecha)[:4])
        if self.anio is None:
            self.anio = anio
        elif anio > self.anio:
            pago = self.impuesto_pendiente
            self.efectivo -= pago
            self.impuestos_pagados += pago
            self.ganancia_anio = 0.0
            self.anio = anio

    # --- Valuación ---
    def valor(self, precios):
        """Valor si se liquidara hoy: efectivo + acciones − impuesto pendiente del año."""
        return (self.efectivo + sum(n * float(precios.get(t, 0.0)) for t, n in self.posiciones.items())
                - self.impuesto_pendiente)

    def pesos(self, precios):
        total = self.valor(precios)
        return {t: n * float(precios[t]) / total for t, n in self.posiciones.items() if t in precios}

    # --- Operaciones ---
    def _operar(self, ticker, cantidad, precio_visto, motivo, operaciones):
        compra = cantidad > 0
        precio = precio_visto * (1 + self.deslizamiento if compra else 1 - self.deslizamiento)
        self.deslizamiento_pagado += abs(cantidad) * abs(precio - precio_visto)
        monto = abs(cantidad) * precio
        costo = monto * self.comision
        self.efectivo += -cantidad * precio - costo
        self.comisiones_pagadas += costo
        previas = self.posiciones.get(ticker, 0)
        if compra:
            base = previas * self.costos.get(ticker, precio)
            self.costos[ticker] = (base + monto + costo) / (previas + cantidad)
        else:
            # Ganancia (o pérdida) de la venta para el impuesto: lo recibido menos lo que costó.
            self.ganancia_anio += (monto - costo) - abs(cantidad) * self.costos.get(ticker, precio)
        nueva = previas + cantidad
        if nueva == 0:
            self.posiciones.pop(ticker, None)
            self.costos.pop(ticker, None)
        else:
            self.posiciones[ticker] = nueva
        operaciones.append({
            "cartera": self.nombre, "ticker": ticker,
            "tipo": "COMPRA" if cantidad > 0 else "VENTA",
            "acciones": abs(cantidad), "precio": round(precio, 4),
            "monto": round(monto, 2), "comision": round(costo, 2), "motivo": motivo,
        })

    def rebalancear(self, objetivo, precios, motivos=None, tolerancia=0.02, fecha=None):
        """Lleva la cartera a los pesos objetivo {ticker: peso}. Solo compra acciones enteras.

        `tolerancia` evita operaciones pequeñas que solo generarían comisiones.
        Regresa la lista de operaciones realizadas.
        """
        motivos = motivos or {}
        operaciones = []
        if fecha is not None:
            self.cambiar_anio(fecha)
        total = self.valor(precios)
        actuales = self.pesos(precios)

        # Primero ventas (liberan efectivo), luego compras.
        tickers = set(actuales) | set(objetivo)
        ventas = [t for t in tickers if objetivo.get(t, 0) < actuales.get(t, 0) - tolerancia
                  or (t not in objetivo and t in self.posiciones)]
        compras = [t for t in tickers if objetivo.get(t, 0) > actuales.get(t, 0) + tolerancia]

        for t in ventas:
            if t not in precios:
                continue
            precio = float(precios[t])
            deseadas = math.floor(objetivo.get(t, 0) * total / precio)
            cantidad = deseadas - self.posiciones.get(t, 0)
            if cantidad < 0:
                self._operar(t, cantidad, precio, motivos.get(t, "rebalanceo"), operaciones)

        for t in compras:
            if t not in precios:
                continue
            precio = float(precios[t])
            deseadas = math.floor(objetivo[t] * total / precio)
            cantidad = deseadas - self.posiciones.get(t, 0)
            # No gastar más efectivo del disponible (incluyendo deslizamiento y comisión).
            alcanza = math.floor(self.efectivo / (precio * (1 + self.deslizamiento) * (1 + self.comision)))
            cantidad = min(cantidad, alcanza)
            if cantidad > 0:
                self._operar(t, cantidad, precio, motivos.get(t, "rebalanceo"), operaciones)
        return operaciones

    # --- Guardar / cargar ---
    def a_dict(self):
        return {"nombre": self.nombre, "efectivo": self.efectivo, "comision": self.comision,
                "posiciones": self.posiciones, "comisiones_pagadas": self.comisiones_pagadas,
                "deslizamiento": self.deslizamiento, "isr": self.isr, "costos": self.costos,
                "deslizamiento_pagado": self.deslizamiento_pagado, "impuestos_pagados": self.impuestos_pagados,
                "anio": self.anio, "ganancia_anio": self.ganancia_anio,
                "impuesto_pendiente": self.impuesto_pendiente}

    @classmethod
    def de_dict(cls, d):
        c = cls(d["nombre"], d["efectivo"], d["comision"], d.get("deslizamiento", DESLIZAMIENTO), d.get("isr", ISR))
        c.posiciones = {t: int(n) for t, n in d["posiciones"].items()}
        c.costos = {t: float(v) for t, v in d.get("costos", {}).items()}
        c.comisiones_pagadas = d.get("comisiones_pagadas", 0.0)
        c.deslizamiento_pagado = d.get("deslizamiento_pagado", 0.0)
        c.impuestos_pagados = d.get("impuestos_pagados", 0.0)
        c.anio = d.get("anio")
        c.ganancia_anio = d.get("ganancia_anio", 0.0)
        return c

    def guardar(self, ruta):
        ruta.write_text(json.dumps(self.a_dict(), indent=2, ensure_ascii=False))

    @classmethod
    def cargar(cls, ruta):
        return cls.de_dict(json.loads(ruta.read_text()))
