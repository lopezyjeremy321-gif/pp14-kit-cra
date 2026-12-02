"""Verificación de PP14: axe (WCAG 2.2 AA + buenas prácticas) en EN, ES y la política CVD, claro y oscuro; móvil 390 px sin
scroll horizontal; el reloj de reporte usado de verdad (se cambian tipo y fechas y se compara con kitcra.plazos); el libro de
versiones con 3 versiones y 1 sembrada; /.well-known/security.txt servido y válido; artefactos servidos. Une el resultado
con verificacion/pipeline.json en verificacion/resultados.json. Uso: python scripts/verify_site.py (puerto 4641)"""
import functools
import json
import re
import subprocess
import sys
import threading
from datetime import datetime
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from kitcra import securitytxt  # noqa: E402
from kitcra.plazos import plazos  # noqa: E402

TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]
PAGINAS = ("/cra-kit/", "/es/kit-cra/", "/politica-cvd/")
PUERTO = 4641


class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def guess_type(self, path):
        return "text/javascript" if str(path).endswith(".js") else super().guess_type(path)


def leer_reloj(pg):
    return {k: pg.inner_text(f"#r-{k}") for k in ("alerta", "notif", "final", "base", "aviso")}


def main():
    s = ThreadingHTTPServer(("127.0.0.1", PUERTO), functools.partial(Q, directory=str(ROOT / "site")))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{PUERTO}"
    out, errores, axe = {"axe": {}}, [], Axe()
    shots = ROOT / "docs" / "capturas"
    shots.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for scheme in ("light", "dark"):
            ctx = b.new_context(color_scheme=scheme, viewport={"width": 1280, "height": 900})
            pg = ctx.new_page()
            for path in PAGINAS:
                pg.goto(base + path)
                v = axe.run(pg, options={"runOnly": {"type": "tag", "values": TAGS}}).response["violations"]
                out["axe"][f"{path} {scheme}"] = [{"id": x["id"], "n": len(x["nodes"]), "target": x["nodes"][0]["target"]} for x in v]
            pg.goto(base + PAGINAS[1])
            pg.screenshot(path=str(shots / f"pagina-{'oscuro' if scheme == 'dark' else 'claro'}.png"), full_page=(scheme == "light"))
            if scheme == "light":
                pg.goto(base + PAGINAS[0])
                pg.screenshot(path=str(ROOT / "web" / "og.png"), clip={"x": 0, "y": 0, "width": 1200, "height": 630})
            ctx.close()

        ctx = b.new_context(viewport={"width": 1280, "height": 900})
        pg = ctx.new_page()
        pg.on("pageerror", lambda e: errores.append(str(e)))
        pg.on("console", lambda m: errores.append(m.text) if m.type == "error" else None)
        pg.goto(base + PAGINAS[0])
        libro = {"versiones": pg.locator(".libro .rel").count(), "sembradas": pg.locator(".libro .rel.sembrada").count(), "hitos": pg.locator(".drill li").count()}
        reloj_inicial = leer_reloj(pg)
        # uso real 1: vulnerabilidad sin corrección todavía
        pg.fill("#f-con", "2026-12-24T22:15")
        pg.fill("#f-cor", "")
        vuln_sin = leer_reloj(pg)
        # uso real 2: incidente grave con notificación enviada
        pg.check("input[value=incidente]")
        pg.fill("#f-con", "2027-01-29T08:00")
        pg.fill("#f-not", "2027-01-31T10:00")
        incid = leer_reloj(pg)
        campo_cor_oculto = pg.locator("#campo-correccion").is_hidden()
        pg.locator("#reloj-sec").scroll_into_view_if_needed()
        pg.screenshot(path=str(shots / "reloj.png"))
        r = pg.request.get(base + "/.well-known/security.txt")
        st_txt = r.text() if r.status == 200 else ""
        st_val = securitytxt.validar(st_txt, url="https://pp14-kit-cra.vercel.app/.well-known/security.txt")
        archivos = {}
        for f in ("/releases/v1.1.0/sbom.cdx.json", "/releases/v1.1.0/sbom.spdx.json", "/releases/v1.1.0/sbom.cdx.json.sigstore.json", "/releases/cosign.pub",
                  "/releases/v1.2.0/vex.openvex.json", "/kit-salida/reporte-simulacro/ALERTA-TEMPRANA-24H.md", "/kit-salida/reporte-simulacro/NOTIFICACION-72H.md",
                  "/kit-salida/reporte-simulacro/INFORME-FINAL.md", "/docs/ci/release-cra.yml", "/docs/RUNBOOK-REPORTE.md"):
            rr = pg.request.get(base + f)
            archivos[f] = rr.status == 200 and len(rr.body()) > 100
        ctx.close()
        m = b.new_context(viewport={"width": 390, "height": 844}, color_scheme="dark")
        pg = m.new_page()
        for path in PAGINAS:
            pg.goto(base + path)
            out[f"movil_sin_scroll_horizontal {path}"] = pg.evaluate("document.documentElement.scrollWidth <= innerWidth")
        pg.goto(base + PAGINAS[1])
        pg.screenshot(path=str(shots / "movil-oscuro.png"))
        b.close()
    s.shutdown()

    def dia(iso):  # "2026-12-25T22:15Z" → "25"
        return str(int(iso[8:10])) if iso else None
    esp_v = plazos("vulnerabilidad", "2026-12-24T22:15")
    esp_i = plazos("incidente", "2027-01-29T08:00", notificacion_enviada="2027-01-31T10:00")
    out["axe_total"] = sum(sum(x["n"] for x in v) for v in out["axe"].values())
    pipe = json.loads((ROOT / "verificacion" / "pipeline.json").read_text(encoding="utf-8"))
    pruebas = subprocess.run([sys.executable, "-X", "utf8", "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"], cwd=ROOT, capture_output=True, text=True)
    n = re.search(r"Ran (\d+) tests", pruebas.stderr)
    res = {"fecha": datetime.now().strftime("%Y-%m-%d"), "pipeline": pipe, "sitio": {
        "libro": libro, "reloj": {"inicial": reloj_inicial, "vulnerabilidad_sin_correccion": {"pagina": vuln_sin, "python": esp_v},
                                  "incidente": {"pagina": incid, "python": esp_i}},
        "security_txt_sitio": {"servido": bool(st_txt), "valido": st_val["valido"], "errores": st_val["errores"]}, "archivos": archivos,
        "axe_violaciones_total": out["axe_total"], "paginas_x_modos": len(out["axe"]), "errores_js": errores,
        "movil_sin_scroll_horizontal": all(v for k, v in out.items() if k.startswith("movil_"))},
        "pruebas": {"ejecutadas": int(n.group(1)) if n else 0, "ok": pruebas.returncode == 0, "saltadas": pruebas.stderr.count("skipped")}}
    rels = pipe["releases"]
    res["criterios"] = {
        "cada_release_publica_sbom_firmado": len(rels) == 3 and all(all(r["firmas_verificadas"].values()) for r in rels),
        "sbom_alterado_no_verifica": not any(r["sbom_alterado_verifica"] for r in rels),
        "sbom_cyclonedx_y_spdx": all((ROOT / "releases" / f"v{r['version']}" / f).exists() for r in rels for f in ("sbom.cdx.json", "sbom.spdx.json")),
        "vulnerabilidad_sembrada_detectada_solo_en_v1_1_0": pipe["sembrada"]["principal"] is not None and pipe["sembrada"]["principal"]["afecta_a"] == ["1.1.0"],
        "borrador_de_reporte_con_plazos": pipe["simulacro"] is not None and not pipe["simulacro"]["sin_rellenar"] and pipe["simulacro"]["plazos"]["informe_final"] == "2026-12-04T10:00Z",
        "kev_consultado": pipe["kev"].get("consultado", False),
        "security_txt_valido": pipe["securitytxt"]["demo"]["valido"] and pipe["securitytxt"]["sitio"]["valido"] and st_val["valido"],
        "reloj_vulnerabilidad_igual_que_python": dia(esp_v["alerta_temprana"]) in vuln_sin["alerta"] and dia(esp_v["notificacion"]) in vuln_sin["notif"] and esp_v["informe_final"] is None and vuln_sin["aviso"] != "",
        "reloj_incidente_igual_que_python": dia(esp_i["alerta_temprana"]) in incid["alerta"] and dia(esp_i["informe_final"]) in incid["final"] and "2027" in incid["final"] and campo_cor_oculto,
        "libro_3_versiones_1_sembrada": libro == {"versiones": 3, "sembradas": 1, "hitos": 5},
        "archivos_servidos": all(archivos.values()),
        "axe_0": out["axe_total"] == 0, "movil_ok": res["sitio"]["movil_sin_scroll_horizontal"], "sin_errores_js": not errores, "pruebas_ok": res["pruebas"]["ok"],
    }
    (ROOT / "verificacion" / "resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"criterios": res["criterios"], "sitio": res["sitio"]}, ensure_ascii=False, indent=1))
    print(json.dumps(out["axe"], ensure_ascii=False))


if __name__ == "__main__":
    main()
