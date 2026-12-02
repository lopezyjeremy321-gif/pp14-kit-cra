# PP14 · kit-cra: Cyber Resilience Act preparation kit

Open-source kit for small software and IoT studios selling in the EU: **signed SBOMs on every release, vulnerability
scanning, a register and VEX, a coordinated vulnerability disclosure (CVD) policy, security.txt (RFC 9116) and a 24/72-hour
ENISA reporting runbook**. Tested for real on a fictional product, "Termostato Coral (demo)".

Case study: https://pp14-kit-cra.vercel.app/ · Implementation service (N17): https://n17-servicio-kit-cra.vercel.app/cra-readiness/

> The kit helps you prepare. It does **not** make a product compliant and it is not legal advice. Product
> classification, risk assessment and conformity assessment belong to the manufacturer and its lawyer.

## Dates (official sources opened on 2 Dec 2026)
- **11 Sep 2026**: reporting of actively exploited vulnerabilities and severe incidents (Art. 14), also for products
  already on the market (Art. 69(3)). https://digital-strategy.ec.europa.eu/en/policies/cra-reporting
- **11 Dec 2027**: everything else. https://digital-strategy.ec.europa.eu/en/policies/cra-summary
- Deadlines: early warning 24 h, notification 72 h, final report 14 days after a fix (vulnerability) or one month after
  the notification (incident).

## Obligation → kit piece
| Reference | Obligation | Piece |
|---|---|---|
| Annex I, Part II (1) | Machine-readable SBOM | Syft → CycloneDX + SPDX, `docs/ci/release-cra.yml` |
| Annex I, Part II (2) | Identify and handle vulnerabilities | Grype + vulnerability register |
| Annex I, Part II (4) | Advisories on fixed vulnerabilities | OpenVEX per release |
| Annex I, Part II (5) | CVD policy | `plantillas/POLITICA-CVD.en.md` |
| Annex I, Part II (6) | Contact address | `kitcra/securitytxt.py` (generate + validate RFC 9116) |
| Annex I, Part II (7) | Secure update distribution | cosign / Sigstore signatures |
| Art. 14 | 24 h / 72 h / final report | `plantillas/reporte/`, `kitcra/plazos.py`, `docs/RUNBOOK-REPORTING.en.md` |
| Art. 13(8), Art. 7, Annexes III-IV, Art. 28, 32 | Support period, classification, risk, conformity | **outside the kit** |

## Real results (`verificacion/resultados.json`, 2 Dec 2026)
- 3 releases, 113 components each, CycloneDX + SPDX SBOMs, 6/6 signatures verified, tampered SBOM rejected.
- Seeded PyYAML 5.3.1 → GHSA-8q59-q68h-6hv4 / CVE-2020-14343 (Critical) found **only** in v1.1.0, fixed in v1.2.0.
- Checked against CISA KEV (catalog 2026.11.30): not listed, so in real life it would not trigger mandatory reporting.
  The drill assumes evidence of exploitation and produces three complete drafts (deadlines 13 Nov, 15 Nov, 4 Dec 2026).
- 9 other real findings in Express and zod dependencies, marked VEX "under_investigation" (not triaged).
- security.txt valid; site: axe 0 violations (EN, ES, light, dark), no horizontal scroll at 390 px, reporting clock
  used in the browser equals Python; 15/15 tests pass.

## Run it
```
python scripts/release.py
python scripts/build_site.py && python scripts/verify_site.py
python -m unittest discover -s tests -t .
```

Author: Jeremy López · Jeiperd Solutions · MIT licence
