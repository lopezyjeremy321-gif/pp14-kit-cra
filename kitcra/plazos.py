"""Plazos de reporte del art. 14 del CRA (Reglamento (UE) 2024/2847), según el resumen de la Comisión:
https://digital-strategy.ec.europa.eu/en/policies/cra-reporting
- alerta temprana: 24 h desde que el fabricante tiene conocimiento;
- notificación: 72 h desde que tiene conocimiento;
- informe final: vulnerabilidad explotada activamente → a más tardar 14 días después de que haya una medida correctora;
  incidente grave → en el plazo de un mes desde la notificación de 72 h.
Las obligaciones de reporte aplican desde el 11 sep 2026. Esto es una ayuda de cálculo, no asesoría legal.
web/plazos.js repite exactamente esta lógica (tests/test_kit.py compara ambas con node)."""
from __future__ import annotations

from calendar import monthrange
from datetime import datetime, timedelta, timezone

INICIO_REPORTE = datetime(2026, 9, 11, tzinfo=timezone.utc)
APLICACION_GENERAL = datetime(2027, 12, 11, tzinfo=timezone.utc)
TIPOS = ("vulnerabilidad", "incidente")


def _dt(iso: str | None) -> datetime | None:
    if not iso:
        return None
    s = iso.strip().replace("Z", "+00:00")
    d = datetime.fromisoformat(s)
    return d.replace(tzinfo=timezone.utc) if d.tzinfo is None else d.astimezone(timezone.utc)


def _iso(d: datetime | None) -> str | None:
    return None if d is None else d.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")


def sumar_mes(d: datetime) -> datetime:
    """Mismo día del mes siguiente; si no existe (31 → 30/28), último día de ese mes."""
    y, m = (d.year + 1, 1) if d.month == 12 else (d.year, d.month + 1)
    return d.replace(year=y, month=m, day=min(d.day, monthrange(y, m)[1]))


def plazos(tipo: str, conocimiento: str, notificacion_enviada: str | None = None, correccion: str | None = None) -> dict:
    """tipo: 'vulnerabilidad' (explotada activamente) o 'incidente' (grave). Fechas ISO 8601; sin zona = UTC.
    Devuelve los tres plazos en ISO UTC (minutos) y avisos. El informe final queda en None si falta el dato que lo dispara."""
    if tipo not in TIPOS:
        raise ValueError(f"tipo debe ser uno de {TIPOS}")
    t0 = _dt(conocimiento)
    alerta, notif = t0 + timedelta(hours=24), t0 + timedelta(hours=72)
    if tipo == "vulnerabilidad":
        c = _dt(correccion)
        final = None if c is None else c + timedelta(days=14)
        base_final = "correccion+14d"
    else:
        n = _dt(notificacion_enviada) or notif
        final = sumar_mes(n)
        base_final = "notificacion+1mes"
    avisos = []
    if t0 < INICIO_REPORTE:
        avisos.append("antes_de_aplicacion")
    if tipo == "vulnerabilidad" and final is None:
        avisos.append("final_pendiente_de_correccion")
    return {"tipo": tipo, "conocimiento": _iso(t0), "alerta_temprana": _iso(alerta), "notificacion": _iso(notif),
            "informe_final": _iso(final), "base_final": base_final, "avisos": avisos}
