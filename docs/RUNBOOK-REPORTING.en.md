# CRA reporting runbook (Article 14) and vulnerability handling

For a team of 2 to 10 people. Operational help, **not legal advice**: product classification and the final decision to
notify belong to the manufacturer and its counsel. Sources: Commission page on reporting
(https://digital-strategy.ec.europa.eu/en/policies/cra-reporting) and the Commission CRA FAQ
(https://ec.europa.eu/newsroom/dae/redirection/document/122331).

## 0. Before anything happens
- [ ] A reporting owner and a deputy with access to ENISA's Single Reporting Platform (SRP).
- [ ] Know the CSIRT of the Member State of your main establishment in the EU.
- [ ] A signed SBOM for **every** release (`releases/v*/`), so "which versions ship X?" takes minutes.
- [ ] security.txt published, CVD policy linked (`kit-salida/`).
- [ ] This runbook available outside the systems that could be affected.

## 1. Intake: what arrived?
| Signal | Example | Next |
|---|---|---|
| Scanner finding in CI | Grype flags PyYAML 5.3.1 Critical | Triage. **Not** reportable by itself |
| Researcher report via CVD contact | email to security@ | Acknowledge within 3 business days; triage |
| Evidence of exploitation | customer, CSIRT, telemetry, threat report | **Clock starts**: record the UTC time you became aware |

The Commission FAQ explains that a vulnerability reported in good faith with no evidence of malicious exploitation is
not "actively exploited" and need not be notified (voluntary notification is possible under Article 15).

## 2. Triage (same day)
1. Which releases ship it? Look the component up in each release's SBOM.
2. Is it exploitable in our product? Record the conclusion in VEX. Never mark `not_affected` without analysis.
3. Is there **reliable evidence** of exploitation by a malicious actor? Is it in CISA KEV? (the kit checks).
4. Is it a **severe incident** affecting the product's security? Same clock; final report within one month.

## 3. Reporting clock (only for active exploitation or a severe incident)
| Step | Deadline | Kit piece |
|---|---|---|
| Early warning | 24 h from awareness | `plantillas/reporte/ALERTA-TEMPRANA-24H.md` |
| Notification | 72 h from awareness | `plantillas/reporte/NOTIFICACION-72H.md` |
| Final report (vulnerability) | ≤14 days after a corrective measure is available | `plantillas/reporte/INFORME-FINAL.md` |
| Final report (severe incident) | 1 month from the 72 h notification | `plantillas/reporte/INFORME-FINAL.md` |

Submit **only** through ENISA's SRP; the kit never sends anything. According to the Commission summary, micro and small
enterprises cannot be fined for missing the 24-hour deadline; the other deadlines still apply.

## 4. Fix, advise, close
Fixed release with its signed SBOM; VEX `fixed`; public advisory; free, securely distributed update; register row closed
with evidence; a 30-minute review of what changes in CI.
