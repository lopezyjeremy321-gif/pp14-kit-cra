# PP14 · kit-cra: preparación para el Reglamento de Ciberresiliencia (CRA)

Kit abierto para pequeños estudios de software e IoT que venden en la UE: **SBOM firmados en cada versión, escaneo de
vulnerabilidades, registro y VEX, política de divulgación coordinada (CVD), security.txt (RFC 9116) y un runbook de
reporte a ENISA en 24/72 horas**. Probado de verdad sobre un producto ficticio, «Termostato Coral (demo)».

Caso de estudio: https://pp14-kit-cra.vercel.app/es/kit-cra/ · English: https://pp14-kit-cra.vercel.app/ ·
Servicio de implantación (N17): https://n17-servicio-kit-cra.vercel.app/es/cra/

> El kit ayuda a prepararse; **no hace que un producto cumpla la ley ni es asesoría legal**. La clasificación del
> producto, la evaluación de riesgos y la de conformidad las decide el fabricante con un abogado.

![Caso de estudio](docs/capturas/pagina-claro.png)

## Fechas (fuentes oficiales abiertas el 2 dic 2026)
| Fecha | Qué aplica | Fuente |
|---|---|---|
| 11 sep 2026 | Reporte de vulnerabilidades explotadas activamente e incidentes graves (art. 14), también de productos ya en el mercado (art. 69.3) | https://digital-strategy.ec.europa.eu/en/policies/cra-reporting · FAQ de la Comisión https://ec.europa.eu/newsroom/dae/redirection/document/122331 |
| 11 dic 2027 | Todo lo demás (requisitos esenciales, gestión de vulnerabilidades, conformidad, CE) | https://digital-strategy.ec.europa.eu/en/policies/cra-summary |

Plazos del art. 14: alerta temprana 24 h, notificación 72 h, informe final 14 días después de la corrección
(vulnerabilidad) o un mes tras la notificación (incidente). El reporte ya rige; lo demás es **preparación, no compra urgente**.

## Obligación → pieza del kit
| Referencia | Obligación | Pieza |
|---|---|---|
| Anexo I, parte II (1) | SBOM legible por máquina | `kitcra/herramientas.py` (Syft → CycloneDX + SPDX), `docs/ci/release-cra.yml` |
| Anexo I, parte II (2) | Identificar y tratar vulnerabilidades | Grype + `kit-salida/registro-vulnerabilidades.json` |
| Anexo I, parte II (4) | Avisos sobre vulnerabilidades corregidas | VEX OpenVEX por versión (`releases/v*/vex.openvex.json`) |
| Anexo I, parte II (5) | Política CVD | `plantillas/POLITICA-CVD.{en,es}.md` → `kit-salida/` |
| Anexo I, parte II (6) | Dirección de contacto | `kitcra/securitytxt.py` (genera y valida RFC 9116) |
| Anexo I, parte II (7) | Distribución segura de actualizaciones | firma cosign / Sigstore de los SBOM |
| Art. 14 | Reporte 24 h / 72 h / final | `plantillas/reporte/`, `kitcra/plazos.py`, `docs/RUNBOOK-REPORTE.md` |
| Art. 13(8), art. 7, anexos III-IV, art. 28 y 32 | Soporte, clasificación, riesgos, conformidad | **fuera del kit**: fabricante + abogado |

## Resultados reales (`verificacion/resultados.json`, 2 dic 2026)
| Comprobación | Resultado |
|---|---|
| Herramientas | Syft 1.57.2, Grype 0.122.1, cosign 3.1.6 (descargadas de sus releases oficiales, SHA-256 comprobado) |
| Versiones publicadas | 3; cada una con SBOM CycloneDX y SPDX firmados; 6/6 firmas verifican; un SBOM alterado **no** verifica |
| Componentes por versión | 113 (npm + Python) |
| Vulnerabilidad sembrada | PyYAML 5.3.1 → GHSA-8q59-q68h-6hv4 / CVE-2020-14343 (Critical), detectada **solo** en v1.1.0 y corregida en v1.2.0 |
| CISA KEV | consultado (catálogo 2026.11.30): CVE-2020-14343 no está → en la vida real no obligaría a notificar |
| Simulacro de reporte | 3 borradores sin huecos; plazos: alerta 13 nov 09:00 UTC, notificación 15 nov 09:00, final 4 dic 10:00 |
| Otros hallazgos reales | 9 en dependencias de Express y zod (3 High, 4 Medium, 2 Low), en las tres versiones; VEX «under_investigation» porque no se triaron |
| security.txt | válido (demo y el de este sitio, servido en `/.well-known/security.txt`) |
| Sitio | axe 0 violaciones (EN, ES y política CVD; claro y oscuro); móvil sin scroll horizontal; reloj de reporte usado en el navegador = Python |
| Pruebas | 15/15 OK (incluye JS = Python con node) |

## Cómo correrlo
```
pip install -r requirements.txt           # playwright y axe solo para verify_site
# Syft, Grype y cosign desde sus releases oficiales (o defina KITCRA_SYFT, KITCRA_GRYPE, KITCRA_COSIGN)
python scripts/release.py                  # 3 versiones: SBOM, escaneo, firma, VEX, KEV, borradores, CVD, security.txt
python scripts/build_site.py && python scripts/verify_site.py
python -m unittest discover -s tests -t .
```
En su repo: copie `docs/ci/release-cra.yml` a `.github/workflows/` (firma sin claves con Sigstore en cada tag `v*`).

## Límites
- Nunca envía nada a ENISA: los reportes son borradores para que una persona los apruebe y los suba a la plataforma única.
- La demo firma con una clave local generada al vuelo (fuera de git) y sin registro de transparencia.
- No pude abrir EUR-Lex de forma automática (desafío anti-bots); usé las páginas y la FAQ de la Comisión.

Autor: Jeremy López · Jeiperd Solutions · Licencia MIT
