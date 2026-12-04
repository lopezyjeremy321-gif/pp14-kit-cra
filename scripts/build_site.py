"""Genera site/: caso de estudio EN (/cra-kit/ y /) y ES (/es/kit-cra/ y /es/), con la cabecera «libro de releases» hecha
con los datos reales de verificacion/pipeline.json, la tabla obligación → pieza del kit, el reloj de reporte (web/plazos.js),
la política CVD del propio sitio (/politica-cvd/), /.well-known/security.txt y los artefactos firmados de releases/.
Uso: python scripts/build_site.py (después de scripts/release.py)"""
from __future__ import annotations

import html
import json
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from kitcra import gestion  # noqa: E402

SITE = ROOT / "site"
URL = "https://pp14-kit-cra.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/pp14-kit-cra"
NEG = "https://n17-servicio-kit-cra.vercel.app"
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"
E = html.escape
P = json.loads((ROOT / "verificacion" / "pipeline.json").read_text(encoding="utf-8"))
CHK = json.loads((ROOT / "kit-salida" / "checklist.json").read_text(encoding="utf-8"))

FUENTES = [
    ("Commission · CRA reporting obligations", "Comisión · obligaciones de reporte del CRA", "https://digital-strategy.ec.europa.eu/en/policies/cra-reporting"),
    ("Commission · CRA summary", "Comisión · resumen del CRA", "https://digital-strategy.ec.europa.eu/en/policies/cra-summary"),
    ("Commission · CRA FAQ (PDF)", "Comisión · preguntas frecuentes del CRA (PDF)", "https://ec.europa.eu/newsroom/dae/redirection/document/122331"),
    ("Regulation (EU) 2024/2847 on EUR-Lex", "Reglamento (UE) 2024/2847 en EUR-Lex", "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32024R2847"),
    ("RFC 9116 · security.txt", "RFC 9116 · security.txt", "https://www.rfc-editor.org/rfc/rfc9116"),
    ("CISA Known Exploited Vulnerabilities catalog", "Catálogo CISA de vulnerabilidades explotadas", "https://www.cisa.gov/known-exploited-vulnerabilities-catalog"),
    ("Syft", "Syft", "https://github.com/anchore/syft"), ("Grype", "Grype", "https://github.com/anchore/grype"), ("cosign (Sigstore)", "cosign (Sigstore)", "https://github.com/sigstore/cosign"),
    ("OpenVEX", "OpenVEX", "https://github.com/openvex/spec"),
]

T = {
    "en": {"path": "/cra-kit/", "other": "/es/kit-cra/", "ol": "Español", "title": "CRA kit for small manufacturers · SBOM, security.txt, CVD and ENISA reporting runbook",
           "desc": "Open-source Cyber Resilience Act preparation kit: signed SBOMs in CI, vulnerability scanning, VEX, a coordinated disclosure policy, security.txt and a 24/72-hour reporting runbook, tested on a demo product.",
           "skip": "Skip to content", "tag": "Open-source CRA kit", "reg": "Regulation (EU) 2024/2847: vulnerability reporting applies since 11 Sep 2026.",
           "h1": "Cyber Resilience Act (CRA) kit for small manufacturers, ready for your next release",
           "hero": "Three releases of a fictional smart thermostat went through the kit. Every release got a CycloneDX and an SPDX SBOM, a vulnerability scan and a cosign signature that verifies. The dependency I broke on purpose in v1.1.0 was caught, and the 24 h, 72 h and final report drafts came out with their deadlines.",
           "led_h": "Release ledger (real run)", "comp": "components", "firm": "SBOMs signed and verified", "alt": "tampered SBOM rejected", "seed": "seeded", "hall": "findings",
           "drill_h": "Reporting drill on v1.1.0", "drill": ["became aware", "early warning", "notification", "fix released", "final report"],
           "cta": "Get the kit on GitHub", "cta2": "Need help implementing it?",
           "map_h": "Obligation → kit piece", "map_p": "What the kit gives you for each obligation. Items marked “outside” need the manufacturer or a lawyer: the kit does not decide them.",
           "th": ["Reference", "Obligation", "Kit piece and evidence", "Status in the demo"], "est": {"hecho": "covered", "pendiente": "pending", "fuera": "outside the kit"},
           "dates_h": "Dates that matter", "dates": [("10 Dec 2024", "The CRA entered into force."), ("11 Jun 2026", "Rules on conformity assessment bodies apply (Chapter IV)."),
                                                    ("11 Sep 2026", "Manufacturers must report actively exploited vulnerabilities and severe incidents, also for products placed on the market before December 2027 (Art. 69(3))."),
                                                    ("11 Dec 2027", "All other obligations apply: essential requirements, vulnerability handling, conformity, CE marking.")],
           "dates_n": "Reporting is already live, the rest is preparation: there is time to do it calmly, release by release.",
           "res_h": "What the run produced", "res": "Results",
           "clock_h": "Reporting clock", "clock_p": "Enter when you became aware of an actively exploited vulnerability or a severe incident. Times are UTC. Calculated in your browser, nothing is sent. A calculation aid, not legal advice.",
           "f_tipo": "What happened?", "t_v": "Actively exploited vulnerability", "t_i": "Severe incident", "f_con": "Became aware (UTC)", "f_cor": "Corrective measure available (UTC, optional)", "f_not": "72 h notification sent (UTC, optional)",
           "o": ["Early warning", "Notification", "Final report", "Final report counted from"],
           "tx": {"pendiente": "pending: starts when a fix is available", "invalida": "Check the date.", "correccion+14d": "corrective measure + 14 days", "notificacion+1mes": "72 h notification + 1 month",
                  "antes_de_aplicacion": "Note: that date is before 11 Sep 2026, when reporting started.", "final_pendiente_de_correccion": "The final report clock starts once a corrective measure is available."},
           "use_h": "Use it", "use": ["Copy docs/ci/release-cra.yml to .github/workflows/ in your repo: every v* tag gets SBOMs, a scan, keyless Sigstore signatures and the files on the release.",
                                      "Generate your security.txt and CVD policy with kitcra (Python) and publish them at /.well-known/security.txt.",
                                      "Print the reporting runbook, name an owner and a deputy, and run the drill once.",
                                      "Keep the register and VEX files up to date: they answer “which releases are affected?” in minutes."],
           "files_h": "Files from the demo run", "lim_h": "Limits", "lim": ["The kit does not make a product compliant and is not legal advice. Product classification, risk assessment and conformity assessment need the manufacturer and a lawyer.",
                                                                        "Nothing is ever sent to ENISA: reports are drafts for a person to approve and submit through the Single Reporting Platform.",
                                                                        "The demo signs with a local key and no transparency log; the CI workflow uses keyless Sigstore signing.",
                                                                        "The product, company and dates are fictional. The vulnerabilities are real public advisories found by Grype in real package versions.",
                                                                        "I could not open the EUR-Lex text automatically (bot challenge); dates and deadlines are taken from the Commission pages and FAQ linked below."],
           "src_h": "Sources", "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4)", "lic": "MIT licence",
           "neg": "Want it set up in your CI with a drill? See the implementation service.", "neg_l": "CRA readiness service"},
    "es": {"path": "/es/kit-cra/", "other": "/cra-kit/", "ol": "English", "title": "Kit CRA para pequeños fabricantes · SBOM, security.txt, CVD y runbook de reporte a ENISA",
           "desc": "Kit abierto de preparación para el Reglamento de Ciberresiliencia: SBOM firmados en CI, escaneo de vulnerabilidades, VEX, política de divulgación coordinada, security.txt y runbook de reporte en 24/72 horas, probado en un producto de demostración.",
           "skip": "Saltar al contenido", "tag": "Kit CRA abierto", "reg": "Reglamento (UE) 2024/2847: el reporte de vulnerabilidades se aplica desde el 11 sep 2026.",
           "h1": "Kit del Reglamento de Ciberresiliencia (CRA) para fabricantes pequeños, listo para su próxima versión",
           "hero": "Pasé tres versiones de un termostato inteligente ficticio por el kit. Cada versión tuvo su SBOM CycloneDX y SPDX, su escaneo de vulnerabilidades y una firma cosign que verifica. La dependencia que rompí a propósito en la v1.1.0 se detectó, y salieron los borradores de 24 h, 72 h e informe final con sus plazos.",
           "led_h": "Libro de versiones (ejecución real)", "comp": "componentes", "firm": "SBOM firmados y verificados", "alt": "SBOM alterado rechazado", "seed": "sembrada", "hall": "hallazgos",
           "drill_h": "Simulacro de reporte sobre la v1.1.0", "drill": ["conocimiento", "alerta temprana", "notificación", "corrección publicada", "informe final"],
           "cta": "Descargue el kit en GitHub", "cta2": "¿Necesita ayuda para implantarlo?",
           "map_h": "Obligación → pieza del kit", "map_p": "Qué le da el kit para cada obligación. Lo marcado «fuera del kit» lo decide el fabricante con su abogado: el kit no lo decide.",
           "th": ["Referencia", "Obligación", "Pieza del kit y evidencia", "Estado en la demo"], "est": {"hecho": "cubierto", "pendiente": "pendiente", "fuera": "fuera del kit"},
           "dates_h": "Fechas que importan", "dates": [("10 dic 2024", "Entra en vigor el CRA."), ("11 jun 2026", "Aplican las normas sobre organismos de evaluación de la conformidad (capítulo IV)."),
                                                      ("11 sep 2026", "Los fabricantes deben reportar vulnerabilidades explotadas activamente e incidentes graves, también de productos puestos en el mercado antes de diciembre de 2027 (art. 69.3)."),
                                                      ("11 dic 2027", "Aplica todo lo demás: requisitos esenciales, gestión de vulnerabilidades, conformidad, marcado CE.")],
           "dates_n": "El reporte ya rige; lo demás es preparación: hay tiempo para hacerlo con calma, versión a versión.",
           "res_h": "Lo que produjo la ejecución", "res": "Resultados",
           "clock_h": "Reloj de reporte", "clock_p": "Indique cuándo tuvo conocimiento de una vulnerabilidad explotada activamente o de un incidente grave. Horas en UTC. Se calcula en su navegador; no se envía nada. Ayuda de cálculo, no asesoría legal.",
           "f_tipo": "¿Qué pasó?", "t_v": "Vulnerabilidad explotada activamente", "t_i": "Incidente grave", "f_con": "Conocimiento (UTC)", "f_cor": "Medida correctora disponible (UTC, opcional)", "f_not": "Notificación de 72 h enviada (UTC, opcional)",
           "o": ["Alerta temprana", "Notificación", "Informe final", "El informe final se cuenta desde"],
           "tx": {"pendiente": "pendiente: empieza cuando haya corrección", "invalida": "Revise la fecha.", "correccion+14d": "medida correctora + 14 días", "notificacion+1mes": "notificación de 72 h + 1 mes",
                  "antes_de_aplicacion": "Ojo: esa fecha es anterior al 11 sep 2026, cuando empezó el reporte.", "final_pendiente_de_correccion": "El plazo del informe final empieza cuando haya una medida correctora."},
           "use_h": "Úselo", "use": ["Copie docs/ci/release-cra.yml a .github/workflows/ de su repo: cada tag v* genera los SBOM, el escaneo, firmas Sigstore sin claves y sube los archivos al release.",
                                     "Genere su security.txt y su política CVD con kitcra (Python) y publíquelos en /.well-known/security.txt.",
                                     "Imprima el runbook de reporte, nombre un responsable y un suplente y haga el simulacro una vez.",
                                     "Mantenga al día el registro y los VEX: responden «¿qué versiones están afectadas?» en minutos."],
           "files_h": "Archivos de la ejecución de demostración", "lim_h": "Límites", "lim": ["El kit no hace que un producto cumpla la ley ni es asesoría legal. La clasificación del producto, la evaluación de riesgos y la de conformidad las hace el fabricante con un abogado.",
                                                                                           "Nunca se envía nada a ENISA: los reportes son borradores que una persona aprueba y sube por la plataforma única de reporte.",
                                                                                           "La demo firma con una clave local y sin registro de transparencia; el workflow de CI usa firma Sigstore sin claves.",
                                                                                           "El producto, la empresa y las fechas son ficticios. Las vulnerabilidades son avisos públicos reales que Grype encontró en versiones reales de paquetes.",
                                                                                           "No pude abrir el texto de EUR-Lex de forma automática (desafío anti-bots); fechas y plazos salen de las páginas y la FAQ de la Comisión enlazadas abajo."],
           "src_h": "Fuentes", "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4)", "lic": "Licencia MIT",
           "neg": "¿Lo quiere implantado en su CI y con un simulacro? Vea el servicio de implantación.", "neg_l": "Servicio de preparación CRA"},
}

MESES = {"en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], "es": ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]}


def fecha(iso: str, lang: str) -> str:
    d = datetime.fromisoformat(iso.replace("Z", "+00:00"))
    return f"{d.day} {MESES[lang][d.month - 1]} · {d:%H:%M} UTC"


def head(lang, title, desc, path):
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{URL}{path}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:image" content="{URL}/og.png">
<meta name="theme-color" content="#101826"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/site.css">"""


def libro(lang: str, t: dict) -> str:
    grav = ("Critical", "High", "Medium", "Low")
    cards = []
    for r in P["releases"]:
        pg = r["escaneo"]["por_gravedad"]
        sembrada = r["version"] == "1.1.0"
        barras = "".join(f'<li class="sev sev-{g.lower()}"><span class="n">{pg.get(g, 0)}</span> {g}</li>' for g in grav)
        firmas = all(r["firmas_verificadas"].values())
        cards.append(f"""<li class="rel{' sembrada' if sembrada else ''}"><p class="ver">v{r['version']}</p><p class="fecha">{E(fecha(r['fecha'], lang)[:6].strip(' ·'))} 2026</p>
<p class="big">{r['componentes']} <span>{t['comp']}</span></p><p class="pyyaml">PyYAML {', '.join(r['pyyaml'])}{f' · <b>{t["seed"]}</b>' if sembrada else ''}</p>
<ul class="sevs" aria-label="{r['escaneo']['total']} {t['hall']}">{barras}</ul>
<p class="ok">{'✓' if firmas else '✗'} {t['firm']}</p><p class="ok">{'✓' if not r['sbom_alterado_verifica'] else '✗'} {t['alt']}</p></li>""")
    pl = P["simulacro"]["plazos"]
    hitos = [pl["conocimiento"], pl["alerta_temprana"], pl["notificacion"], "2026-11-20T10:00Z", pl["informe_final"]]
    linea = "".join(f'<li><span class="h">{E(n)}</span><time datetime="{h}">{E(fecha(h, lang))}</time></li>' for n, h in zip(t["drill"], hitos))
    s = P["sembrada"]["principal"]
    return f"""<h2 class="led-h">{t['led_h']}</h2><ol class="libro">{''.join(cards)}</ol>
<h2 class="led-h">{t['drill_h']} · <code>{E(s['id'])}</code> / <code>{E(s['alias'][0])}</code></h2><ol class="drill">{linea}</ol>"""


def tabla_mapa(lang, t):
    filas = "".join(f'<tr><td><code>{E(c["ref"])}</code></td><td>{E(c[lang])}</td><td>{E(c["evidencia"] or "—")}</td><td><span class="est est-{c["estado"]}">{t["est"][c["estado"]]}</span></td></tr>' for c in CHK)
    return f'<div class="tabla" tabindex="0" role="region" aria-label="{"Tabla" if lang == "es" else "Table"}: {t["map_h"]}"><table><caption class="sr">{t["map_h"]}</caption><thead><tr>{"".join(f"<th scope=col>{h}</th>" for h in t["th"])}</tr></thead><tbody>{filas}</tbody></table></div>'


def resultados(lang):
    es = lang == "es"
    k, s, reg, st = P["kev"], P["sembrada"]["principal"], P["registro"], P["securitytxt"]
    h = P["herramientas"]
    filas = [
        ("Herramientas" if es else "Tools", f"Syft {h['syft']} · Grype {h['grype']} · cosign {h['cosign']}"),
        ("Versiones publicadas" if es else "Releases published", "3 (v1.0.0, v1.1.0, v1.2.0) · " + ("6 SBOM firmados, 6 firmas verificadas" if es else "6 signed SBOMs, 6 signatures verified")),
        ("Vulnerabilidad sembrada" if es else "Seeded vulnerability", f"{s['paquete']} {s['version']} · {s['id']} ({s['alias'][0]}) · {s['gravedad']} · " + (f"solo en v1.1.0, corregida en v{s['corregida_en_producto']}" if es else f"only in v1.1.0, fixed in v{s['corregida_en_producto']}")),
        ("¿En el catálogo CISA KEV?" if es else "In the CISA KEV catalog?", ("no" if not k.get("en_kev") else ", ".join(k["en_kev"])) + f" (catálogo {k.get('version_catalogo')}, {k.get('total_catalogo')} CVE)" if es else ("no" if not k.get("en_kev") else ", ".join(k["en_kev"])) + f" (catalog {k.get('version_catalogo')}, {k.get('total_catalogo')} CVEs)"),
        ("Registro de vulnerabilidades" if es else "Vulnerability register", f"{reg['filas']} " + (f"filas: {reg['corregidas']} corregida, {reg['abiertas']} abiertas en dependencias de Express y zod (VEX «under_investigation», sin triaje)" if es else f"rows: {reg['corregidas']} fixed, {reg['abiertas']} open in Express and zod dependencies (VEX “under_investigation”, not triaged)")),
        ("security.txt (RFC 9116)", ("válido" if es else "valid") + " · demo + " + ("el de este sitio" if es else "this site's own")) if st["demo"]["valido"] and st["sitio"]["valido"] else ("security.txt", "ERROR"),
        ("Borradores del simulacro" if es else "Drill drafts", "3 · " + ("sin campos vacíos" if es else "no empty fields") if not P["simulacro"]["sin_rellenar"] else "?"),
    ]
    return "<dl class=\"res\">" + "".join(f"<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>" for a, b in filas) + "</dl>"


def reloj(lang, t):
    datos = {**t["tx"]}
    return f"""<form id="reloj" class="reloj"><fieldset><legend>{t['f_tipo']}</legend>
<label class="radio"><input type="radio" name="tipo" value="vulnerabilidad" checked> {t['t_v']}</label><label class="radio"><input type="radio" name="tipo" value="incidente"> {t['t_i']}</label></fieldset>
<label for="f-con">{t['f_con']}</label><input id="f-con" name="conocimiento" type="datetime-local" value="2026-11-12T09:00" required>
<div id="campo-correccion"><label for="f-cor">{t['f_cor']}</label><input id="f-cor" name="correccion" type="datetime-local" value="2026-11-20T10:00"></div>
<div id="campo-notif" hidden><label for="f-not">{t['f_not']}</label><input id="f-not" name="notif" type="datetime-local"></div></form>
<dl class="reloj-out" aria-live="polite"><div><dt>{t['o'][0]}</dt><dd id="r-alerta">—</dd></div><div><dt>{t['o'][1]}</dt><dd id="r-notif">—</dd></div>
<div><dt>{t['o'][2]}</dt><dd id="r-final">—</dd></div><div><dt>{t['o'][3]}</dt><dd id="r-base">—</dd></div></dl><p id="r-aviso" class="aviso-reloj" aria-live="polite"></p>
<script type="application/json" id="datos-reloj">{json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")}</script>"""


def archivos(lang):
    es = lang == "es"
    items = [("/releases/v1.1.0/sbom.cdx.json", "SBOM CycloneDX v1.1.0"), ("/releases/v1.1.0/sbom.spdx.json", "SBOM SPDX v1.1.0"),
             ("/releases/v1.1.0/sbom.cdx.json.sigstore.json", "Firma (bundle Sigstore)" if es else "Signature (Sigstore bundle)"), ("/releases/cosign.pub", "Clave pública cosign" if es else "cosign public key"),
             ("/releases/v1.1.0/vex.openvex.json", "VEX v1.1.0"), ("/releases/v1.2.0/vex.openvex.json", "VEX v1.2.0"),
             ("/kit-salida/reporte-simulacro/ALERTA-TEMPRANA-24H.md", "Borrador alerta 24 h" if es else "24 h early warning draft"),
             ("/kit-salida/reporte-simulacro/NOTIFICACION-72H.md", "Borrador notificación 72 h" if es else "72 h notification draft"),
             ("/kit-salida/reporte-simulacro/INFORME-FINAL.md", "Borrador informe final" if es else "Final report draft"),
             ("/kit-salida/security.txt", "security.txt (demo)"), ("/.well-known/security.txt", "security.txt " + ("de este sitio" if es else "of this site")),
             ("/kit-salida/POLITICA-CVD." + lang + ".md", "Política CVD (demo)" if es else "CVD policy (demo)"),
             ("/docs/RUNBOOK-REPORTE.md" if es else "/docs/RUNBOOK-REPORTING.en.md", "Runbook de reporte" if es else "Reporting runbook"),
             ("/docs/ci/release-cra.yml", "Workflow de GitHub Actions" if es else "GitHub Actions workflow")]
    return '<ul class="files">' + "".join(f'<li><a href="{u}">{E(n)}</a></li>' for u, n in items) + "</ul>"


def page(lang: str) -> str:
    t = T[lang]
    otro = "es" if lang == "en" else "en"
    fuentes = "".join(f'<li><a href="{u}">{E(es if lang == "es" else en)}</a></li>' for en, es, u in FUENTES)
    ld = {"@context": "https://schema.org", "@type": "SoftwareSourceCode", "name": "kit-cra", "description": t["desc"], "codeRepository": REPO, "license": "https://opensource.org/licenses/MIT",
          "author": {"@type": "Person", "name": "Jeremy López"}}
    return head(lang, t["title"], t["desc"], t["path"]) + f"""<link rel="alternate" hreflang="en" href="{URL}/cra-kit/"><link rel="alternate" hreflang="es" href="{URL}/es/kit-cra/">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t['skip']}</a>
<header class="hallmark"><div class="bar"><span class="tag">{t['tag']}</span><a href="{t['other']}" hreflang="{otro}" lang="{otro}">{t['ol']}</a></div>
<div class="hero"><h1>{E(t['h1'])}</h1><p class="sub">{E(t['hero'])}</p><p class="registro">{t['reg']}</p>
<p class="acciones"><a class="cta" href="{REPO}">{t['cta']}</a><a class="cta sec" href="{NEG}{'/es/cra/' if lang == 'es' else '/cra-readiness/'}">{t['cta2']}</a></p>{libro(lang, t)}</div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-dates"><h2 id="h-dates">{t['dates_h']}</h2><ol class="fechas">{''.join(f'<li><b>{E(a)}</b><span>{E(b)}</span></li>' for a, b in t['dates'])}</ol><p class="lead">{E(t['dates_n'])}</p></section>
<section aria-labelledby="h-map"><h2 id="h-map">{t['map_h']}</h2><p class="lead">{E(t['map_p'])}</p>{tabla_mapa(lang, t)}</section>
<section aria-labelledby="h-res"><h2 id="h-res">{t['res_h']}</h2>{resultados(lang)}</section>
<section id="reloj-sec" aria-labelledby="h-clock"><h2 id="h-clock">{t['clock_h']}</h2><p class="lead">{E(t['clock_p'])}</p><div class="reloj-grid">{reloj(lang, t)}</div></section>
<section aria-labelledby="h-use"><h2 id="h-use">{t['use_h']}</h2><ol class="pasos">{''.join(f'<li>{E(x)}</li>' for x in t['use'])}</ol>
<h3>{t['files_h']}</h3>{archivos(lang)}<p class="aviso">{E(t['neg'])} <a href="{NEG}{'/es/cra/' if lang == 'es' else '/cra-readiness/'}">{t['neg_l']}</a></p></section>
<section aria-labelledby="h-lim"><h2 id="h-lim">{t['lim_h']}</h2><ul class="no">{''.join(f'<li>{E(x)}</li>' for x in t['lim'])}</ul></section>
<section aria-labelledby="h-src"><h2 id="h-src">{t['src_h']}</h2><ul class="src">{fuentes}</ul></section>
</main><footer class="wrap"><p>{t['foot']} · <a href="mailto:{MAIL}">{MAIL}</a> · <a href="{REPO}">GitHub</a> · {t['lic']}</p></footer><script src="/plazos.js"></script></body></html>"""


def md(texto: str) -> str:
    def linea(s):
        s = E(s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<![\w*])\*(?!\*)(.+?)\*(?!\w)", r"<em>\1</em>", s)
        s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
        return re.sub(r"(?<![\"=])(https?://[^\s)<]+)", r'<a href="\1">\1</a>', s)
    out = []
    for b in texto.strip().split("\n\n"):
        b = b.strip()
        ls = b.split("\n")
        if b.startswith("# "):
            out.append(f"<h1>{linea(b[2:])}</h1>")
        elif b.startswith("## "):
            out.append(f"<h2>{linea(b[3:])}</h2>")
        elif ls[0].startswith("|"):
            celdas = [[c.strip() for c in l.strip("|").split("|")] for l in ls if not re.match(r"^\|[-| ]+\|$", l)]
            out.append('<div class="tabla" tabindex="0" role="region" aria-label="Table"><table><thead><tr>' + "".join(f"<th scope=col>{linea(c)}</th>" for c in celdas[0]) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join(f"<td>{linea(c)}</td>" for c in f) + "</tr>" for f in celdas[1:]) + "</tbody></table></div>")
        elif all(l.startswith(("- ", "  ")) for l in ls):
            items, cur = [], ""
            for l in ls:
                if l.startswith("- "):
                    if cur:
                        items.append(cur)
                    cur = l[2:]
                else:
                    cur += " " + l.strip()
            items.append(cur)
            out.append("<ul>" + "".join(f"<li>{linea(x)}</li>" for x in items) + "</ul>")
        else:
            out.append(f"<p>{linea(' '.join(ls))}</p>")
    return "\n".join(out)


def politica_sitio() -> str:
    texto = gestion.politica_cvd("en", {"producto": "the pp14-kit-cra website and repository", "fabricante": "Jeremy López (Jeiperd Solutions)",
                                         "contacto": MAIL, "securitytxt": URL + "/.well-known/security.txt"})
    return head("en", "Coordinated vulnerability disclosure policy · pp14-kit-cra", "How to report a security problem in this site or repository.", "/politica-cvd/") + f"""</head><body><a class="skip" href="#main">Skip to content</a>
<main id="main" class="wrap articulo">{md(texto)}<p><a href="/cra-kit/">Back to the CRA kit</a></p></main><footer class="wrap"><p>{T['en']['foot']}</p></footer></body></html>"""


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    for d in ("cra-kit", "es/kit-cra", "politica-cvd", ".well-known", "docs/ci"):
        (SITE / d).mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    for f in ("site.css", "plazos.js", "favicon.svg", "vercel.json"):
        shutil.copy(ROOT / "web" / f, SITE / f)
    if (ROOT / "web" / "og.png").exists():
        shutil.copy(ROOT / "web" / "og.png", SITE / "og.png")
    shutil.copy(ROOT / "web" / "security.txt", SITE / ".well-known" / "security.txt")
    shutil.copytree(ROOT / "releases", SITE / "releases", ignore=shutil.ignore_patterns("vulnerabilidades.grype.json"))
    shutil.copytree(ROOT / "kit-salida", SITE / "kit-salida")
    for f in ("RUNBOOK-REPORTE.md", "RUNBOOK-REPORTING.en.md", "ci/release-cra.yml"):
        src = ROOT / "docs" / f
        if not src.exists() and f == "ci/release-cra.yml":  # el workflow se movió a .github/workflows (commit 0ab1f7f)
            src = ROOT / ".github" / "workflows" / "release-cra.yml"
        shutil.copy(src, SITE / "docs" / f)
    for lang, rutas in (("en", ("", "cra-kit")), ("es", ("es", "es/kit-cra"))):
        for r in rutas:
            (SITE / r).mkdir(parents=True, exist_ok=True)
            (SITE / r / "index.html").write_text(page(lang), encoding="utf-8")
    (SITE / "politica-cvd" / "index.html").write_text(politica_sitio(), encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in ("/cra-kit/", "/es/kit-cra/", "/politica-cvd/")) + "</urlset>\n", encoding="utf-8")
    print("site/ listo:", sum(1 for _ in SITE.rglob("*") if _.is_file()), "archivos")


if __name__ == "__main__":
    main()
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
