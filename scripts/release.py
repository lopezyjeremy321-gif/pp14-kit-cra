"""Simula en local lo que hace docs/ci/release-cra.yml en GitHub Actions, para las tres versiones del producto ejemplo:
copia el producto con las dependencias de esa versión → SBOM CycloneDX y SPDX (Syft) → escaneo (Grype) → firma de los SBOM
(cosign) y verificación → publica en releases/<versión>/. Después: registro de vulnerabilidades, VEX por versión, comprobación
en el catálogo CISA KEV, borradores de reporte del simulacro, política CVD, security.txt y checklist.
Salida: releases/, kit-salida/ y verificacion/pipeline.json. Uso: python scripts/release.py"""
from __future__ import annotations

import json
import shutil
import sys
import tempfile
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from kitcra import gestion, herramientas as H, securitytxt  # noqa: E402

EJ = ROOT / "ejemplo"
REL = ROOT / "releases"
SAL = ROOT / "kit-salida"
CLAVES = ROOT / ".claves"            # fuera de git (.gitignore): clave privada de demostración
KEV_URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
SITIO = "https://pp14-kit-cra.vercel.app"


def construir(rel: dict, dest: Path) -> None:
    shutil.copytree(EJ / "termostato-coral", dest)
    (dest / "firmware" / "requirements.txt").write_text("\n".join(rel["firmware_requirements"]) + "\n", encoding="utf-8")
    pkg = json.loads((dest / "app-web" / "package.json").read_text(encoding="utf-8"))
    pkg["version"] = rel["version"]
    (dest / "app-web" / "package.json").write_text(json.dumps(pkg, indent=2) + "\n", encoding="utf-8")


def kev(ids: set[str]) -> dict:
    try:
        with urllib.request.urlopen(urllib.request.Request(KEV_URL, headers={"User-Agent": "kit-cra"}), timeout=60) as r:
            cat = json.load(r)
    except Exception as e:  # sin red: se anota y se sigue
        return {"consultado": False, "error": str(e)}
    en_kev = sorted(v["cveID"] for v in cat["vulnerabilities"] if v["cveID"] in ids)
    return {"consultado": True, "version_catalogo": cat.get("catalogVersion"), "fecha_catalogo": cat.get("dateReleased"),
            "total_catalogo": cat.get("count"), "cves_consultados": sorted(ids), "en_kev": en_kev}


def main():
    meta = json.loads((EJ / "releases.json").read_text(encoding="utf-8"))
    for d in (REL, SAL):
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True)
    priv, pub = H.generar_claves(CLAVES)
    shutil.copy(pub, REL / "cosign.pub")
    herram = {n: H.version(n) for n in ("syft", "grype", "cosign")}
    resultados = []
    for rel in meta["releases"]:
        v = rel["version"]
        destino = REL / f"v{v}"
        with tempfile.TemporaryDirectory() as tmp:
            prod = Path(tmp) / "termostato-coral"
            construir(rel, prod)
            s = H.sbom(prod, "termostato-coral", v, destino)
        esc = H.escanear(s["cyclonedx"], destino)
        firmados = {}
        for f in (s["cyclonedx"], s["spdx"]):
            H.firmar(f, priv)
            firmados[f.name] = H.verificar(f, REL / "cosign.pub")
        # prueba negativa: un SBOM alterado no debe verificar
        alterado = Path(tempfile.mkdtemp()) / s["cyclonedx"].name
        alterado.write_text(s["cyclonedx"].read_text(encoding="utf-8").replace("PyYAML", "PyYAMl", 1), encoding="utf-8")
        shutil.copy(destino / (s["cyclonedx"].name + ".sigstore.json"), alterado.with_name(alterado.name + ".sigstore.json"))
        alterado_verifica = H.verificar(alterado, REL / "cosign.pub")
        pyyaml = [c for c in json.loads(s["cyclonedx"].read_text(encoding="utf-8"))["components"] if c["name"].lower() == "pyyaml"]
        resultados.append({"version": v, "fecha": rel["fecha"], "nota": rel["nota"], "componentes": s["componentes"], "ecosistemas": s["ecosistemas"],
                           "pyyaml": [c["version"] for c in pyyaml], "escaneo": esc, "firmas_verificadas": firmados, "sbom_alterado_verifica": alterado_verifica})
        print(f"v{v}: {s['componentes']} componentes, {esc['total']} hallazgos {esc['por_gravedad']}, firmas {firmados}, alterado verifica={alterado_verifica}")

    reg = gestion.registro(resultados)
    (SAL / "registro-vulnerabilidades.json").write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
    ahora = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    purl = "pkg:generic/coral-hogar/termostato-coral"
    for r in resultados:
        doc = gestion.vex(purl, reg, r["version"], meta["fabricante"], ahora)
        (REL / f"v{r['version']}" / "vex.openvex.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
        r["vex"] = {s["status"]: sum(1 for x in doc["statements"] if x["status"] == s["status"]) for s in doc["statements"]}

    # La vulnerabilidad sembrada: la más grave de PyYAML que afecta a la v1.1.0 y no a la v1.0.0
    sembradas = [f for f in reg if f["paquete"].lower() == "pyyaml" and f["afecta_a"] == ["1.1.0"]]
    principal = sembradas[0] if sembradas else None
    ids = {x for f in sembradas for x in [f["id"], *f["alias"]] if x.startswith("CVE-")}
    kev_res = kev(ids) if ids else {"consultado": False, "error": "sin CVE"}
    reporte = gestion.borradores_reporte(meta, principal, meta["simulacro"], SAL / "reporte-simulacro") if principal else None

    for lang in ("en", "es"):
        (SAL / f"POLITICA-CVD.{lang}.md").write_text(gestion.politica_cvd(lang, {"producto": meta["producto"], "fabricante": meta["fabricante"],
            "contacto": meta["contacto"].removeprefix("mailto:"), "securitytxt": meta["web"] + "/.well-known/security.txt"}), encoding="utf-8")
    exp = datetime.now(timezone.utc).replace(microsecond=0) + timedelta(days=180)
    st_demo = securitytxt.generar([meta["contacto"]], exp, canonical=meta["web"] + "/.well-known/security.txt", politica=meta["web"] + "/security/cvd")
    (SAL / "security.txt").write_text(st_demo, encoding="utf-8")
    st_sitio = securitytxt.generar(["mailto:jeremy@jeiperdservices.com"], exp,
                                   canonical=SITIO + "/.well-known/security.txt", politica=SITIO + "/politica-cvd/")
    (ROOT / "web" / "security.txt").write_text(st_sitio, encoding="utf-8")
    val_demo, val_sitio = securitytxt.validar(st_demo), securitytxt.validar(st_sitio, url=SITIO + "/.well-known/security.txt")

    evid = {"sbom": "releases/v*/sbom.cdx.json, sbom.spdx.json", "registro": "kit-salida/registro-vulnerabilidades.json",
            "firma": "releases/v*/*.sigstore.json + releases/cosign.pub", "cvd": "kit-salida/POLITICA-CVD.en.md, .es.md",
            "securitytxt": "kit-salida/security.txt", "vex": "releases/v*/vex.openvex.json", "reporte": "kit-salida/reporte-simulacro/"}
    chk = gestion.checklist(evid)
    (SAL / "checklist.json").write_text(json.dumps(chk, ensure_ascii=False, indent=1), encoding="utf-8")

    out = {"fecha": ahora, "herramientas": herram, "producto": meta["producto"], "releases": [{k: v for k, v in r.items() if k != "escaneo"} | {"escaneo": {k: r["escaneo"][k] for k in ("total", "por_gravedad", "db")}} for r in resultados],
           "sembrada": {"principal": principal, "todas": [f["id"] for f in sembradas]}, "kev": kev_res,
           "simulacro": None if not reporte else {"plazos": reporte["plazos"], "archivos": [str(a.relative_to(ROOT)).replace("\\", "/") for a in reporte["archivos"].values()], "sin_rellenar": reporte["sin_rellenar"]},
           "securitytxt": {"demo": {"valido": val_demo["valido"], "errores": val_demo["errores"]}, "sitio": {"valido": val_sitio["valido"], "errores": val_sitio["errores"]}},
           "registro": {"filas": len(reg), "abiertas": sum(1 for f in reg if f["estado"] == "abierta"), "corregidas": sum(1 for f in reg if f["estado"] == "corregida")},
           "checklist": {e: sum(1 for c in chk if c["estado"] == e) for e in ("hecho", "pendiente", "fuera")}}
    (ROOT / "verificacion").mkdir(exist_ok=True)
    (ROOT / "verificacion" / "pipeline.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("sembrada", "kev", "simulacro", "securitytxt", "registro", "checklist")}, ensure_ascii=False, indent=1)[:3000])


if __name__ == "__main__":
    main()
