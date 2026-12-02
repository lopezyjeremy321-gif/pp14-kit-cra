"""Envoltorios finos de las herramientas abiertas que usa el kit: Syft (SBOM), Grype (vulnerabilidades) y cosign (firma).
Rutas configurables con variables de entorno KITCRA_SYFT, KITCRA_GRYPE, KITCRA_COSIGN; por defecto se buscan en el PATH y en
D:/ClaudeBrain/apps/cra-tools/bin (instalación local de Jeremy). En GitHub Actions se instalan con sus acciones oficiales."""
from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path

LOCAL = Path("D:/ClaudeBrain/apps/cra-tools/bin")


def binario(nombre: str) -> str:
    env = os.environ.get(f"KITCRA_{nombre.upper()}")
    if env:
        return env
    en_path = shutil.which(nombre)
    if en_path:
        return en_path
    local = LOCAL / f"{nombre}.exe"
    if local.exists():
        return str(local)
    raise FileNotFoundError(f"No encuentro {nombre}. Instálelo desde su web oficial o defina KITCRA_{nombre.upper()}.")


def _run(args: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace", check=True, **kw)


def version(nombre: str) -> str:
    out = _run([binario(nombre), "version"]).stdout + ""
    for linea in out.splitlines():
        if linea.strip().lower().startswith(("version:", "gitversion:")):
            return linea.split(":", 1)[1].strip()
    return out.strip().splitlines()[0] if out.strip() else "?"


def sbom(directorio: Path, nombre: str, version_producto: str, destino: Path) -> dict:
    """Genera SBOM CycloneDX 1.6 JSON y SPDX 2.3 JSON del directorio con Syft. Devuelve rutas y nº de componentes."""
    destino.mkdir(parents=True, exist_ok=True)
    cdx, spdx = destino / "sbom.cdx.json", destino / "sbom.spdx.json"
    env = {**os.environ, "SYFT_CHECK_FOR_APP_UPDATE": "false"}
    _run([binario("syft"), "scan", f"dir:{directorio}", "--source-name", nombre, "--source-version", version_producto,
          "-o", f"cyclonedx-json={cdx}", "-o", f"spdx-json={spdx}", "-q"], env=env)
    datos = json.loads(cdx.read_text(encoding="utf-8"))
    comps = [c for c in datos.get("components", []) if c.get("type") == "library"]
    return {"cyclonedx": cdx, "spdx": spdx, "componentes": len(comps),
            "ecosistemas": sorted({c.get("purl", "pkg:?/").split(":")[1].split("/")[0] for c in comps})}


def escanear(sbom_cdx: Path, destino: Path) -> dict:
    """Escanea el SBOM con Grype y resume hallazgos por gravedad. Guarda el JSON completo."""
    env = {**os.environ, "GRYPE_CHECK_FOR_APP_UPDATE": "false", "GRYPE_DB_AUTO_UPDATE": "false"}
    env.setdefault("GRYPE_DB_CACHE_DIR", "D:/ClaudeBrain/apps/cra-tools/grype-db")
    r = subprocess.run([binario("grype"), f"sbom:{sbom_cdx}", "-o", "json", "-q"], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", env=env)
    if r.returncode not in (0, 1):
        raise RuntimeError(r.stderr)
    datos = json.loads(r.stdout)
    (destino / "vulnerabilidades.grype.json").write_text(json.dumps(datos, indent=1), encoding="utf-8")
    hallazgos = []
    for m in datos.get("matches", []):
        v, a = m["vulnerability"], m["artifact"]
        alias = sorted({x["id"] for x in m.get("relatedVulnerabilities", []) if x.get("id")} - {v["id"]})
        hallazgos.append({"id": v["id"], "alias": alias, "gravedad": v.get("severity", "Unknown"), "paquete": a["name"],
                          "version": a["version"], "tipo": a.get("type"), "corregida_en": v.get("fix", {}).get("versions", []),
                          "purl": a.get("purl", "")})
    hallazgos.sort(key=lambda h: (["Critical", "High", "Medium", "Low", "Negligible", "Unknown"].index(h["gravedad"]) if h["gravedad"] in ["Critical", "High", "Medium", "Low", "Negligible", "Unknown"] else 9, h["id"]))
    por = {}
    for h in hallazgos:
        por[h["gravedad"]] = por.get(h["gravedad"], 0) + 1
    db = datos.get("descriptor", {}).get("db", {})
    return {"hallazgos": hallazgos, "por_gravedad": por, "total": len(hallazgos),
            "db": {k: db.get("status", {}).get(k) or db.get(k) for k in ("built", "schemaVersion")}}


def firmar(archivo: Path, clave: Path, password: str = "") -> Path:
    """Firma el archivo con cosign (clave local, sin subir al registro público de transparencia) y deja un bundle Sigstore."""
    bundle = archivo.with_name(archivo.name + ".sigstore.json")
    env = {**os.environ, "COSIGN_PASSWORD": password}
    _run([binario("cosign"), "sign-blob", "--yes", "--key", str(clave), "--tlog-upload=false", "--use-signing-config=false",
          "--bundle", str(bundle), str(archivo)], env=env)
    return bundle


def verificar(archivo: Path, publica: Path) -> bool:
    bundle = archivo.with_name(archivo.name + ".sigstore.json")
    r = subprocess.run([binario("cosign"), "verify-blob", "--key", str(publica), "--bundle", str(bundle),
                        "--insecure-ignore-tlog=true", str(archivo)], capture_output=True, text=True)
    return r.returncode == 0


def generar_claves(carpeta: Path, password: str = "") -> tuple[Path, Path]:
    carpeta.mkdir(parents=True, exist_ok=True)
    priv, pub = carpeta / "cosign.key", carpeta / "cosign.pub"
    if not priv.exists():
        _run([binario("cosign"), "generate-key-pair"], cwd=carpeta, env={**os.environ, "COSIGN_PASSWORD": password})
    return priv, pub
