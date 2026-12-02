"""Gestión de vulnerabilidades del kit: registro, declaraciones VEX (OpenVEX 0.2.0), borradores de reporte del art. 14 con
plazos y política CVD. Nada se envía: todo queda como borrador para que una persona lo revise y lo suba a la plataforma
única de reporte de ENISA."""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from .plazos import plazos

RAIZ = Path(__file__).resolve().parent.parent
PLANTILLAS = RAIZ / "plantillas"
GRAVES = ("Critical", "High")


def registro(resultados: list[dict]) -> list[dict]:
    """Une los hallazgos de todas las versiones en un registro: una fila por (vulnerabilidad, paquete) con las versiones
    del producto afectadas y la primera versión que ya no la tiene."""
    filas: dict[tuple, dict] = {}
    versiones = [r["version"] for r in resultados]
    for r in resultados:
        for h in r["escaneo"]["hallazgos"]:
            k = (h["id"], h["paquete"], h["version"])
            f = filas.setdefault(k, {**{x: h[x] for x in ("id", "alias", "gravedad", "paquete", "version", "corregida_en")},
                                     "afecta_a": [], "estado": "abierta", "corregida_en_producto": None})
            f["afecta_a"].append(r["version"])
    for f in filas.values():
        ultima = max(versiones.index(v) for v in f["afecta_a"])
        if ultima < len(versiones) - 1:
            f["estado"], f["corregida_en_producto"] = "corregida", versiones[ultima + 1]
    return sorted(filas.values(), key=lambda f: (GRAVES.index(f["gravedad"]) if f["gravedad"] in GRAVES else 9, f["id"]))


def vex(producto_purl: str, registro_: list[dict], version_producto: str, autor: str, fecha: str) -> dict:
    """Documento OpenVEX para una versión del producto. Triada y corregida en una versión posterior → 'affected' con acción;
    detectada pero sin triaje → 'under_investigation' (no se afirma nada que no se haya analizado); ya corregida → 'fixed'."""
    stmts = []
    for f in registro_:
        if version_producto in f["afecta_a"]:
            stmts.append({"vulnerability": {"name": f["id"], "aliases": f["alias"]}, "products": [{"@id": f"{producto_purl}@{version_producto}"}],
                          **({"status": "affected", "action_statement": f"Update {f['paquete']} to {', '.join(f['corregida_en']) or 'a fixed version'} (product release {f['corregida_en_producto']})."} if f["corregida_en_producto"] else
                             {"status": "under_investigation", "status_notes": f"Detected by Grype in {f['paquete']} {f['version']}; exploitability in this product not yet triaged."})})
        elif f["corregida_en_producto"] and _vmayor(version_producto, f["corregida_en_producto"]):
            stmts.append({"vulnerability": {"name": f["id"], "aliases": f["alias"]}, "products": [{"@id": f"{producto_purl}@{version_producto}"}], "status": "fixed"})
    doc = {"@context": "https://openvex.dev/ns/v0.2.0", "author": autor, "timestamp": fecha, "version": 1, "statements": stmts}
    doc["@id"] = "https://openvex.dev/docs/public/kitcra-" + hashlib.sha256(json.dumps(doc, sort_keys=True).encode()).hexdigest()[:16]
    return doc


def _vmayor(a: str, b: str) -> bool:
    return tuple(int(x) for x in a.split(".")) >= tuple(int(x) for x in b.split("."))


def _rellenar(texto: str, datos: dict) -> str:
    for k, v in datos.items():
        texto = texto.replace("{" + k + "}", str(v))
    return texto


def borradores_reporte(producto: dict, fila: dict, sim: dict, destino: Path) -> dict:
    """Genera los tres borradores del art. 14 (alerta 24 h, notificación 72 h, informe final) para un simulacro."""
    p = plazos("vulnerabilidad", sim["conocimiento"], correccion=sim.get("correccion"))
    datos = {"marca": "[SIMULACRO · DRILL · NO ENVIAR]", "tipo_en": "actively exploited vulnerability", "fabricante": producto["fabricante"],
             "producto": producto["producto"], "versiones": ", ".join(fila["afecta_a"]), "conocimiento": p["conocimiento"],
             "alerta_temprana": p["alerta_temprana"], "notificacion": p["notificacion"], "informe_final": p["informe_final"] or "pending: no fix yet",
             "referencia": f"KITCRA-{fila['id']}", "estados": producto["estados"],
             "resumen": f"{fila['paquete']} {fila['version']} ({fila['id']}, {fila['gravedad']}) shipped in firmware release(s) {', '.join(fila['afecta_a'])}. Drill: assume a customer provided reliable evidence of exploitation.",
             "malicioso": "n/a (vulnerability)", "contacto": producto["contacto"], "identificadores": ", ".join([fila["id"], *fila["alias"]]),
             "naturaleza": f"Vulnerable third-party component {fila['paquete']} {fila['version']} in the device firmware.", "gravedad": fila["gravedad"],
             "medidas": f"Release {fila['corregida_en_producto'] or 'pending'} updates {fila['paquete']} to {', '.join(fila['corregida_en']) or '?'}.",
             "medidas_usuarios": f"Install firmware {fila['corregida_en_producto'] or '(pending)'}; until then disable remote configuration upload.",
             "sensibilidad": "TLP:AMBER until the fix is published", "correccion": p and sim.get("correccion") or "pending",
             "descripcion": f"{fila['id']} in {fila['paquete']} {fila['version']} (severity {fila['gravedad']}).", "actor": "unknown (drill)",
             "actualizacion": f"Firmware {fila['corregida_en_producto']} with {fila['paquete']} {', '.join(fila['corregida_en'])}", "causa": "n/a"}
    destino.mkdir(parents=True, exist_ok=True)
    archivos = {}
    for nombre in ("ALERTA-TEMPRANA-24H.md", "NOTIFICACION-72H.md", "INFORME-FINAL.md"):
        salida = destino / nombre
        salida.write_text(_rellenar((PLANTILLAS / "reporte" / nombre).read_text(encoding="utf-8"), datos), encoding="utf-8")
        archivos[nombre] = salida
    return {"plazos": p, "archivos": archivos, "sin_rellenar": [n for n, a in archivos.items() if "{" in a.read_text(encoding="utf-8")]}


def politica_cvd(lang: str, datos: dict) -> str:
    base = {"version": "1.0", "fecha": datetime.now(timezone.utc).date().isoformat(), "idiomas": "English, español",
            "cifrado": "not yet (ask for a Signal or age key)" if lang == "en" else "todavía no (pida una clave age o Signal)",
            "acuse": 3, "triaje": 10, "correccion": 90, "agradecimientos": ""}
    return _rellenar((PLANTILLAS / f"POLITICA-CVD.{lang}.md").read_text(encoding="utf-8"), {**base, **datos})


def checklist(evidencias: dict) -> list[dict]:
    """Checklist de preparación con estado calculado a partir de las evidencias reales del pipeline.
    Estado: 'hecho' (hay evidencia), 'parcial' o 'fuera' (requiere abogado o al fabricante; el kit no lo decide)."""
    e = evidencias
    items = [
        ("sbom", "Annex I, Part II (1)", "SBOM in a machine-readable format for every release", "SBOM legible por máquina en cada versión", e.get("sbom")),
        ("escaneo", "Annex I, Part II (2)", "Vulnerabilities in components identified and tracked", "Vulnerabilidades de componentes identificadas y registradas", e.get("registro")),
        ("firma", "Annex I, Part II (7)", "Updates distributed securely (signed artifacts)", "Actualizaciones distribuidas de forma segura (artefactos firmados)", e.get("firma")),
        ("cvd", "Annex I, Part II (5)", "Coordinated vulnerability disclosure policy", "Política de divulgación coordinada de vulnerabilidades", e.get("cvd")),
        ("contacto", "Annex I, Part II (6)", "Contact address for vulnerability reports (security.txt)", "Dirección de contacto para reportes (security.txt)", e.get("securitytxt")),
        ("vex", "Annex I, Part II (4)", "Advisories on fixed vulnerabilities (VEX + advisory)", "Avisos sobre vulnerabilidades corregidas (VEX + aviso)", e.get("vex")),
        ("reporte", "Art. 14", "24 h / 72 h / final report drafts and a drill", "Borradores 24 h / 72 h / final y un simulacro", e.get("reporte")),
        ("soporte", "Art. 13(8)", "Support period defined (at least 5 years unless shorter use)", "Periodo de soporte definido (mínimo 5 años salvo uso más corto)", None),
        ("clasificacion", "Art. 7, Annex III-IV", "Product classification (default, important, critical)", "Clasificación del producto (por defecto, importante, crítico)", None),
        ("riesgos", "Art. 13(2)", "Cybersecurity risk assessment", "Evaluación de riesgos de ciberseguridad", None),
        ("conformidad", "Art. 28, 32", "Conformity assessment, EU declaration, CE marking", "Evaluación de conformidad, declaración UE, marcado CE", None),
    ]
    fuera = {"clasificacion", "conformidad", "riesgos", "soporte"}
    return [{"id": i, "ref": ref, "en": en, "es": es, "evidencia": ev,
             "estado": "fuera" if i in fuera else ("hecho" if ev else "pendiente")} for i, ref, en, es, ev in items]
