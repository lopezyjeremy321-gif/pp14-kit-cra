"""Pruebas de PP14: plazos del art. 14 (Python = JS con node), validador de security.txt (RFC 9116), registro y VEX,
política CVD sin huecos, resultados reales del pipeline, contraste de los tokens, palabras prohibidas y correos privados."""
import json
import re
import shutil
import subprocess
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from kitcra import gestion, securitytxt
from kitcra.plazos import plazos, sumar_mes

ROOT = Path(__file__).resolve().parent.parent


def _lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


PARES = {"texto": ("#141a24", "#f4f5f7"), "apagado": ("#4a5160", "#ffffff"), "apagado papel": ("#4a5160", "#f4f5f7"), "apagado tabla": ("#4a5160", "#ece8e2"),
         "enlace": ("#0b5f73", "#f4f5f7"), "enlace tarjeta": ("#0b5f73", "#ffffff"), "acento": ("#a8371b", "#ffffff"), "ok": ("#1d6b3a", "#ffffff"),
         "héroe": ("#f2efe9", "#101826"), "héroe apagado": ("#c6cbd6", "#101826"), "registro": ("#ff8f73", "#101826"), "celda": ("#f2efe9", "#182234"),
         "celda apagado": ("#c6cbd6", "#182234"), "celda coral": ("#ff8f73", "#182234"), "crítica": ("#ff9d94", "#182234"), "alta": ("#ffc278", "#182234"),
         "media": ("#f0d98a", "#182234"), "baja": ("#a6dccf", "#182234"), "botón": ("#101826", "#ff8f73"),
         "oscuro texto": ("#eef0f4", "#0c121c"), "oscuro tarjeta": ("#eef0f4", "#151d2b"), "oscuro apagado": ("#c3c9d4", "#151d2b"), "oscuro apagado tabla": ("#c3c9d4", "#1d2738"),
         "oscuro enlace": ("#7fd6e6", "#0c121c"), "oscuro enlace tarjeta": ("#7fd6e6", "#151d2b"), "oscuro acento": ("#ff8f73", "#151d2b"), "oscuro ok": ("#8fe0a8", "#151d2b"),
         "oscuro héroe": ("#c6cbd6", "#0a0f18")}
PROHIBIDAS = re.compile(r"\b(certificad[oa]s?|garantizad[oa]s?|certified|guaranteed)\b", re.I)
PRIVADOS = ("luisfeliz073", "lopezyjeremy321@gmail")


class Contraste(unittest.TestCase):
    def test_tokens(self):
        malos = {k: round(ratio(a, b), 2) for k, (a, b) in PARES.items() if ratio(a, b) < 4.5}
        self.assertFalse(malos, malos)


class Plazos(unittest.TestCase):
    CASOS = [("vulnerabilidad", "2026-11-12T09:00Z", None, "2026-11-20T10:00Z"), ("vulnerabilidad", "2026-11-12T09:00", None, None),
             ("incidente", "2026-01-30T23:30Z", None, None), ("incidente", "2026-12-29T08:00+01:00", "2027-01-31T10:00Z", None),
             ("vulnerabilidad", "2026-09-11", None, "2026-09-12"), ("incidente", "2027-02-26T12:00Z", None, None), ("vulnerabilidad", "2026-09-10T23:59Z", None, None)]

    def test_reglas(self):
        p = plazos("vulnerabilidad", "2026-11-12T09:00Z", correccion="2026-11-20T10:00Z")
        self.assertEqual((p["alerta_temprana"], p["notificacion"], p["informe_final"]), ("2026-11-13T09:00Z", "2026-11-15T09:00Z", "2026-12-04T10:00Z"))
        self.assertIsNone(plazos("vulnerabilidad", "2026-11-12T09:00Z")["informe_final"])
        i = plazos("incidente", "2026-11-12T09:00Z")
        self.assertEqual(i["informe_final"], "2026-12-15T09:00Z")             # 72 h (15 nov) + 1 mes
        self.assertIn("antes_de_aplicacion", plazos("incidente", "2026-09-10T23:59Z")["avisos"])
        self.assertNotIn("antes_de_aplicacion", plazos("incidente", "2026-09-11T00:00Z")["avisos"])
        self.assertEqual(sumar_mes(datetime(2027, 1, 31, tzinfo=timezone.utc)).day, 28)
        with self.assertRaises(ValueError):
            plazos("otro", "2026-11-12")

    def test_js_igual_que_python(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node no instalado")
        js = (f"const K=require({json.dumps(str(ROOT / 'web' / 'plazos.js'))});"
              f"console.log(JSON.stringify({json.dumps(self.CASOS)}.map(a=>K.plazos(...a))))")
        out = json.loads(subprocess.run([node, "-e", js], capture_output=True, text=True, check=True).stdout)
        self.assertEqual(out, [plazos(*c) for c in self.CASOS])


class SecurityTxt(unittest.TestCase):
    AHORA = datetime(2026, 12, 2, tzinfo=timezone.utc)

    def test_generado_valido(self):
        t = securitytxt.generar(["mailto:security@coral.test"], self.AHORA + timedelta(days=180), canonical="https://coral.test/.well-known/security.txt")
        r = securitytxt.validar(t, self.AHORA, url="https://coral.test/.well-known/security.txt")
        self.assertTrue(r["valido"], r["errores"])

    def test_errores(self):
        casos = {"falta Contact": "Expires: 2027-01-01T00:00:00Z\n", "Expires debe": "Contact: mailto:a@b.test\n",
                 "ya pasó": "Contact: mailto:a@b.test\nExpires: 2026-01-01T00:00:00Z\n",
                 "https://": "Contact: mailto:a@b.test\nExpires: 2027-01-01T00:00:00Z\nPolicy: http://b.test/p\n",
                 "mailto:, https:// o tel:": "Contact: security@b.test\nExpires: 2027-01-01T00:00:00Z\n",
                 "RFC 3339": "Contact: mailto:a@b.test\nExpires: 01/01/2027\n",
                 "exactamente una vez": "Contact: mailto:a@b.test\nExpires: 2027-01-01T00:00:00Z\nExpires: 2027-02-01T00:00:00Z\n"}
        for esperado, texto in casos.items():
            r = securitytxt.validar(texto, self.AHORA)
            self.assertFalse(r["valido"], esperado)
            self.assertTrue(any(esperado in e for e in r["errores"]), (esperado, r["errores"]))

    def test_aviso_mas_de_un_anio(self):
        r = securitytxt.validar("Contact: mailto:a@b.test\nExpires: 2028-06-01T00:00:00Z\n", self.AHORA)
        self.assertTrue(r["valido"])
        self.assertTrue(r["avisos"])

    def test_archivos_publicados(self):
        for f in (ROOT / "kit-salida" / "security.txt", ROOT / "web" / "security.txt"):
            if f.exists():
                self.assertTrue(securitytxt.validar(f.read_text(encoding="utf-8"))["valido"], f)


class Gestion(unittest.TestCase):
    def esc(self, *hall):
        return {"hallazgos": [{"id": i, "alias": [], "gravedad": g, "paquete": p, "version": v, "corregida_en": ["9"]} for i, g, p, v in hall]}

    def test_registro_y_vex(self):
        res = [{"version": "1.0.0", "escaneo": self.esc(("A", "High", "x", "1"))},
               {"version": "1.1.0", "escaneo": self.esc(("A", "High", "x", "1"), ("S", "Critical", "pyyaml", "5.3.1"))},
               {"version": "1.2.0", "escaneo": self.esc(("A", "High", "x", "1"))}]
        reg = gestion.registro(res)
        s = next(f for f in reg if f["id"] == "S")
        self.assertEqual((s["afecta_a"], s["estado"], s["corregida_en_producto"]), (["1.1.0"], "corregida", "1.2.0"))
        self.assertEqual(next(f for f in reg if f["id"] == "A")["estado"], "abierta")
        st = {v: {x["vulnerability"]["name"]: x["status"] for x in gestion.vex("pkg:generic/x", reg, v, "a", "t")["statements"]} for v in ("1.0.0", "1.1.0", "1.2.0")}
        self.assertEqual(st["1.1.0"], {"S": "affected", "A": "under_investigation"})
        self.assertEqual(st["1.2.0"]["S"], "fixed")
        self.assertNotIn("S", st["1.0.0"])

    def test_cvd_sin_huecos(self):
        for lang in ("en", "es"):
            t = gestion.politica_cvd(lang, {"producto": "P", "fabricante": "F", "contacto": "c@x.test", "securitytxt": "https://x.test/.well-known/security.txt"})
            self.assertNotRegex(t, r"\{[a-z_]+\}")


class Pipeline(unittest.TestCase):
    def setUp(self):
        f = ROOT / "verificacion" / "pipeline.json"
        if not f.exists():
            self.skipTest("falta ejecutar scripts/release.py")
        self.p = json.loads(f.read_text(encoding="utf-8"))

    def test_sembrada_detectada_solo_en_v110(self):
        s = self.p["sembrada"]["principal"]
        self.assertEqual((s["paquete"], s["version"], s["afecta_a"], s["corregida_en_producto"]), ("pyyaml", "5.3.1", ["1.1.0"], "1.2.0"))
        crit = {r["version"]: r["escaneo"]["por_gravedad"].get("Critical", 0) for r in self.p["releases"]}
        self.assertEqual(crit, {"1.0.0": 0, "1.1.0": 1, "1.2.0": 0})

    def test_firmas(self):
        for r in self.p["releases"]:
            self.assertTrue(all(r["firmas_verificadas"].values()))
            self.assertFalse(r["sbom_alterado_verifica"])

    def test_borradores(self):
        self.assertEqual(self.p["simulacro"]["sin_rellenar"], [])
        self.assertEqual(self.p["simulacro"]["plazos"]["informe_final"], "2026-12-04T10:00Z")


class Textos(unittest.TestCase):
    def archivos(self):
        for base in ("web", "scripts", "kitcra", "plantillas", "docs", "kit-salida"):
            for p in (ROOT / base).rglob("*"):
                if p.suffix in (".md", ".csv", ".py", ".js", ".html", ".css", ".txt", ".yml"):
                    yield p
        yield from (ROOT / x for x in ("README.md", "README.en.md", "AGENTS.md", "DECISIONES.md", "PENDIENTES.md") if (ROOT / x).exists())

    def test_sin_palabras_prohibidas(self):
        malos = [(p.name, m.group(0)) for p in self.archivos() for m in PROHIBIDAS.finditer(p.read_text(encoding="utf-8"))]
        self.assertFalse(malos, malos)

    def test_sin_correos_privados(self):
        for p in self.archivos():
            t = p.read_text(encoding="utf-8").lower()
            for x in PRIVADOS:
                self.assertNotIn(x, t, p.name)

    def test_no_promete_cumplimiento(self):
        for p in (ROOT / "README.md", ROOT / "README.en.md"):
            if p.exists():
                t = p.read_text(encoding="utf-8").lower()
                self.assertNotRegex(t, r"hace cumplir|makes you compliant|ensures compliance|garantiza el cumplimiento")


if __name__ == "__main__":
    unittest.main()
