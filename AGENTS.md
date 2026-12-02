# AGENTS.md · PP14 kit-cra (prueba técnica de N17)

| Qué | Dónde / comando |
|---|---|
| Producto ejemplo ficticio | `ejemplo/termostato-coral/` (app web Node + firmware Python simulado); versiones en `ejemplo/releases.json` |
| Pipeline local (= workflow de CI) | `python scripts/release.py` → `releases/`, `kit-salida/`, `verificacion/pipeline.json` |
| Workflow de GitHub Actions | `docs/ci/release-cra.yml` (no en `.github/workflows/`: el token no tiene ese permiso) |
| Plazos del art. 14 | `kitcra/plazos.py` = `web/plazos.js` (test compara con node) |
| security.txt | `kitcra/securitytxt.py` (generar y validar RFC 9116) |
| Registro, VEX, borradores, CVD, checklist | `kitcra/gestion.py`, `plantillas/` |
| Runbook | `docs/RUNBOOK-REPORTE.md`, `docs/RUNBOOK-REPORTING.en.md` |
| Sitio | `python scripts/build_site.py` → `site/`; `python scripts/verify_site.py` (puerto 4641) |
| Pruebas | `python -m unittest discover -s tests -t .` |

Herramientas: Syft, Grype y cosign en `D:/ClaudeBrain/apps/cra-tools/bin` (o variables `KITCRA_*`). Base de Grype en
`D:/ClaudeBrain/apps/cra-tools/grype-db`.

## Reglas
- `.claves/` (clave privada cosign de demostración) nunca va a git.
- Nunca enviar nada a ENISA ni a un CSIRT: solo borradores.
- No dar opinión legal sobre la clasificación de productos; no decir que el kit «hace cumplir» la ley.
- Escanear solo el producto ejemplo propio.
