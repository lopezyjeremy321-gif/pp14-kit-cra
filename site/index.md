---
title: "CRA kit for small manufacturers | Jeiperd"
description: "Open-source Cyber Resilience Act kit: signed SBOMs in CI, vulnerability scans, VEX, security.txt and 24/72-hour report drafts. Get the kit on GitHub."
url: "https://pp14-kit-cra.vercel.app/cra-kit/"
lang: "en"
updated: "2026-12-04"
---

## Dates that matter

- **10 Dec 2024**The CRA entered into force.
- **11 Jun 2026**Rules on conformity assessment bodies apply (Chapter IV).
- **11 Sep 2026**Manufacturers must report actively exploited vulnerabilities and severe incidents, also for products placed on the market before December 2027 (Art. 69(3)).
- **11 Dec 2027**All other obligations apply: essential requirements, vulnerability handling, conformity, CE marking.

Reporting is already live, the rest is preparation: there is time to do it calmly, release by release.

## Obligation → kit piece

What the kit gives you for each obligation. Items marked “outside” need the manufacturer or a lawyer: the kit does not decide them.

Obligation → kit piece
| Reference | Obligation | Kit piece and evidence | Status in the demo |
| `Annex I, Part II (1)` | SBOM in a machine-readable format for every release | releases/v*/sbom.cdx.json, sbom.spdx.json | covered |
| `Annex I, Part II (2)` | Vulnerabilities in components identified and tracked | kit-salida/registro-vulnerabilidades.json | covered |
| `Annex I, Part II (7)` | Updates distributed securely (signed artifacts) | releases/v*/*.sigstore.json + releases/cosign.pub | covered |
| `Annex I, Part II (5)` | Coordinated vulnerability disclosure policy | kit-salida/POLITICA-CVD.en.md, .es.md | covered |
| `Annex I, Part II (6)` | Contact address for vulnerability reports (security.txt) | kit-salida/security.txt | covered |
| `Annex I, Part II (4)` | Advisories on fixed vulnerabilities (VEX + advisory) | releases/v*/vex.openvex.json | covered |
| `Art. 14` | 24 h / 72 h / final report drafts and a drill | kit-salida/reporte-simulacro/ | covered |
| `Art. 13(8)` | Support period defined (at least 5 years unless shorter use) | — | outside the kit |
| `Art. 7, Annex III-IV` | Product classification (default, important, critical) | — | outside the kit |
| `Art. 13(2)` | Cybersecurity risk assessment | — | outside the kit |
| `Art. 28, 32` | Conformity assessment, EU declaration, CE marking | — | outside the kit |

## What the run produced

ToolsSyft 1.57.2 · Grype 0.122.1 · cosign v3.1.6

Releases published3 (v1.0.0, v1.1.0, v1.2.0) · 6 signed SBOMs, 6 signatures verified

Seeded vulnerabilitypyyaml 5.3.1 · GHSA-8q59-q68h-6hv4 (CVE-2020-14343) · Critical · only in v1.1.0, fixed in v1.2.0

In the CISA KEV catalog?no (catalog 2026.11.30, 1810 CVEs)

Vulnerability register10 rows: 1 fixed, 9 open in Express and zod dependencies (VEX “under_investigation”, not triaged)

security.txt (RFC 9116)valid · demo + this site's own

Drill drafts3 · no empty fields

## Reporting clock

Enter when you became aware of an actively exploited vulnerability or a severe incident. Times are UTC. Calculated in your browser, nothing is sent. A calculation aid, not legal advice.

Early warning—

Notification—

Final report—

Final report counted from—

## Use it

- Copy docs/ci/release-cra.yml to .github/workflows/ in your repo: every v* tag gets SBOMs, a scan, keyless Sigstore signatures and the files on the release.
- Generate your security.txt and CVD policy with kitcra (Python) and publish them at /.well-known/security.txt.
- Print the reporting runbook, name an owner and a deputy, and run the drill once.
- Keep the register and VEX files up to date: they answer “which releases are affected?” in minutes.

### Files from the demo run

- [SBOM CycloneDX v1.1.0](https://pp14-kit-cra.vercel.app/releases/v1.1.0/sbom.cdx.json)
- [SBOM SPDX v1.1.0](https://pp14-kit-cra.vercel.app/releases/v1.1.0/sbom.spdx.json)
- [Signature (Sigstore bundle)](https://pp14-kit-cra.vercel.app/releases/v1.1.0/sbom.cdx.json.sigstore.json)
- [cosign public key](https://pp14-kit-cra.vercel.app/releases/cosign.pub)
- [VEX v1.1.0](https://pp14-kit-cra.vercel.app/releases/v1.1.0/vex.openvex.json)
- [VEX v1.2.0](https://pp14-kit-cra.vercel.app/releases/v1.2.0/vex.openvex.json)
- [24 h early warning draft](https://pp14-kit-cra.vercel.app/kit-salida/reporte-simulacro/ALERTA-TEMPRANA-24H.md)
- [72 h notification draft](https://pp14-kit-cra.vercel.app/kit-salida/reporte-simulacro/NOTIFICACION-72H.md)
- [Final report draft](https://pp14-kit-cra.vercel.app/kit-salida/reporte-simulacro/INFORME-FINAL.md)
- [security.txt (demo)](https://pp14-kit-cra.vercel.app/kit-salida/security.txt)
- [security.txt of this site](https://pp14-kit-cra.vercel.app/.well-known/security.txt)
- [CVD policy (demo)](https://pp14-kit-cra.vercel.app/kit-salida/POLITICA-CVD.en.md)
- [Reporting runbook](https://pp14-kit-cra.vercel.app/docs/RUNBOOK-REPORTING.en.md)
- [GitHub Actions workflow](https://pp14-kit-cra.vercel.app/docs/ci/release-cra.yml)

Want it set up in your CI with a drill? See the implementation service. [CRA readiness service](https://n17-servicio-kit-cra.vercel.app/cra-readiness/)

## Limits

- The kit does not make a product compliant and is not legal advice. Product classification, risk assessment and conformity assessment need the manufacturer and a lawyer.
- Nothing is ever sent to ENISA: reports are drafts for a person to approve and submit through the Single Reporting Platform.
- The demo signs with a local key and no transparency log; the CI workflow uses keyless Sigstore signing.
- The product, company and dates are fictional. The vulnerabilities are real public advisories found by Grype in real package versions.
- I could not open the EUR-Lex text automatically (bot challenge); dates and deadlines are taken from the Commission pages and FAQ linked below.

## Sources

- [Commission · CRA reporting obligations](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting)
- [Commission · CRA summary](https://digital-strategy.ec.europa.eu/en/policies/cra-summary)
- [Commission · CRA FAQ (PDF)](https://ec.europa.eu/newsroom/dae/redirection/document/122331)
- [Regulation (EU) 2024/2847 on EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32024R2847)
- [RFC 9116 · security.txt](https://www.rfc-editor.org/rfc/rfc9116)
- [CISA Known Exploited Vulnerabilities catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [Syft](https://github.com/anchore/syft)
- [Grype](https://github.com/anchore/grype)
- [cosign (Sigstore)](https://github.com/sigstore/cosign)
- [OpenVEX](https://github.com/openvex/spec)

## Frequently asked questions

### Is the Cyber Resilience Act readiness kit open source and can I use it on my own product?

Yes, the kit is on GitHub under the MIT licence. You copy its GitHub Actions workflow into your repo and generate your security.txt and CVD policy with kitcra (Python).

### What does the CRA kit generate on every release of my product?

Every v* tag gets CycloneDX and SPDX SBOMs, a vulnerability scan and keyless Sigstore signatures, and the files are attached to the release. It also keeps a vulnerability register and VEX files that show which releases are affected.

### Does the CRA kit send vulnerability reports to ENISA for me?

No, nothing is ever sent to ENISA. The kit produces 24 h, 72 h and final report drafts that a person approves and submits through the Single Reporting Platform.

### How soon do I have to send the early warning for an actively exploited vulnerability under the CRA?

Within 24 hours of becoming aware, followed by the notification at 72 hours and a final report; reporting applies since 11 Sep 2026. The reporting clock on the page calculates these dates in your browser and is a calculation aid, not legal advice.

### Which Cyber Resilience Act obligations does the kit not cover?

The support period, product classification, cybersecurity risk assessment, and conformity assessment with the EU declaration and CE marking are outside the kit. Those need the manufacturer and a lawyer, and the kit is not legal advice.

### Was the CRA kit tested on a real product release?

It was run on three releases of a fictional smart thermostat, with a dependency broken on purpose in v1.1.0 that the scan caught. The product and company are fictional, but the vulnerabilities are real public advisories found by Grype.

### Who is the CRA readiness kit built for?

For small software and IoT studios that sell products in the EU and need SBOMs, vulnerability handling and a reporting plan without a dedicated security team. The runbook assumes a team of 2 to 10 people.

### When did the Cyber Resilience Act enter into force and when does it fully apply?

It entered into force on 10 Dec 2024. Reporting of actively exploited vulnerabilities and severe incidents applies from 11 Sep 2026, and the rest, including essential requirements and CE marking, from 11 Dec 2027.

### Do CRA reporting duties apply to products I sold before December 2027?

Yes, according to the Commission pages cited on the site, the reporting obligation from 11 Sep 2026 also covers products placed on the market before that date (article 69.3). This is not legal advice.

### What happens on 11 Jun 2026 under the CRA?

The rules on conformity assessment bodies (chapter IV) start to apply. For a small manufacturer the more urgent dates are reporting from 11 Sep 2026 and the rest from 11 Dec 2027.

### When is the final report due after an actively exploited vulnerability?

No later than 14 days after a corrective or mitigating measure is available. For a severe incident, the final report is due one month after the 72-hour notification.

### Where are CRA vulnerability reports submitted?

Through ENISA's Single Reporting Platform, addressed to the CSIRT of the member state where the manufacturer has its main EU establishment. The kit prepares drafts but never submits them.

### Does every vulnerability found by the scanner have to be reported to ENISA?

No, a scanner finding is not reportable on its own. The 24 and 72-hour clock starts when you become aware of reliable evidence that a vulnerability is being actively exploited, or of a severe incident.

### Is a vulnerability reported in good faith by a researcher considered actively exploited?

According to the Commission FAQ cited in the runbook, no: without evidence of malicious exploitation it is not actively exploited, although it can be notified voluntarily under article 15. This is not legal advice.

### Can a small company be fined for missing the 24-hour CRA early warning?

According to the Commission summary cited in the runbook, micro and small enterprises cannot be fined for missing the 24-hour deadline, but the other deadlines still apply. This is not legal advice.

### What is an SBOM and why does the CRA ask for one?

A software bill of materials is a machine-readable list of the components inside a product. The CRA asks manufacturers for one (Annex I, Part II) so they can tell quickly which versions contain a vulnerable component.

### Why does the kit generate both CycloneDX and SPDX SBOMs?

They are the two most widely used SBOM formats, and different customers and tools ask for one or the other; Syft produces both from the same release.

### Which tools does the kit use to build, scan and sign SBOMs?

Syft for the SBOMs, Grype for the vulnerability scan and cosign from Sigstore for the signatures. The run used Syft 1.57.2, Grype 0.122.1 and cosign 3.1.6, downloaded from their official releases with SHA-256 checked.

### What does keyless signing with Sigstore mean in the GitHub workflow?

The workflow signs with a short-lived identity from GitHub's OIDC instead of a long-lived private key you have to guard, and anyone can verify the signature bundle attached to the release.

### Why sign SBOMs at all?

A signature proves the SBOM has not been altered since release. In the test run all 6 signatures verified, and a deliberately altered SBOM failed verification.

### Does the GitHub workflow stop a release with a critical vulnerability?

Yes, the Grype step is set to fail the build when it finds a Critical vulnerability, so the problem is seen before the release goes out.

### How do I add the CRA kit to my own repository?

Copy the release workflow into .github/workflows/ in your repo; every v* tag then produces the SBOMs, the scan and the signatures and attaches them to the release. The security.txt and CVD policy come from kitcra in Python.

### What is a VEX file and how does the kit use it?

VEX (Vulnerability Exploitability eXchange) states whether a product version is actually affected by a known vulnerability. The kit writes one OpenVEX file per release, so you can answer which versions are affected in minutes.

### Which VEX statuses should I use after triage?

affected, not_affected with a justification, under_investigation or fixed. The runbook warns never to mark not_affected without an analysis behind it.

### What vulnerability was seeded in the demo and was it caught?

PyYAML 5.3.1 in v1.1.0, with advisory GHSA-8q59-q68h-6hv4 (CVE-2020-14343, Critical). The scan flagged it only in v1.1.0, and it was fixed in v1.2.0 by going back to PyYAML 6.0.2.

### Would the seeded PyYAML vulnerability have to be reported under the CRA in real life?

Probably not by itself: the kit checked the CISA KEV catalog (2026.11.30) and CVE-2020-14343 is not in it, so there was no evidence of active exploitation. The simulated report was run as a drill.

### Why does the kit check the CISA KEV catalog?

Because KEV lists vulnerabilities known to be exploited in real attacks, which is a useful signal when deciding whether there is evidence of active exploitation; it is one input to triage, not the legal test.

### What other vulnerabilities did the real scan find in the demo product?

Nine findings in Express and zod dependencies, 3 High, 4 Medium and 2 Low, present in all three versions. Their VEX status is under_investigation because they were not triaged.

### What does the vulnerability register in the kit contain?

One row per vulnerability and affected version; in the demo it had 10 rows, 1 fixed and 9 open, so the team can see the status of every finding over time.

### What is a coordinated vulnerability disclosure policy?

It is a public document explaining how people can report security problems in your product, what you do with the report and what they can expect. The CRA asks manufacturers to have one (Annex I, Part II).

### What response times does the CVD policy template propose?

Acknowledge within 3 business days, first assessment within 10 business days and a fix or mitigation within 90 days, sooner if exploited. They are a starting point to adapt to your team.

### Does the CVD policy template include a safe harbour for security researchers?

Yes, it commits not to take legal action against researchers acting in good faith who follow the policy, covering only the manufacturer's own actions. It is a template to adapt with your legal adviser.

### What is security.txt and where should I publish it?

It is a small text file defined in RFC 9116 that tells researchers how to contact you about security issues. It goes at /.well-known/security.txt on your website.

### Does the kit validate my security.txt file?

Yes, kitcra generates and validates it against RFC 9116; both the demo file and the one served by this site passed.

### Why does a security.txt file have an Expires date?

RFC 9116 requires it so stale contact details are not trusted forever. The generated file reminds you to review it before that date.

### What do the 24-hour, 72-hour and final report drafts contain?

Templates with the fields each stage asks for, filled in for the drill; the demo produced 3 drafts with no empty fields, ready for a person to review and submit.

### How does the reporting clock on the page work?

You choose actively exploited vulnerability or severe incident, enter when you became aware in UTC and optionally when a fix was available or the 72-hour notification was sent, and it computes the deadlines in your browser without sending anything.

### What were the deadlines in the reporting drill?

Awareness on 12 Nov at 09:00 UTC gave an early warning by 13 Nov 09:00 and a notification by 15 Nov 09:00; with the fix published on 20 Nov at 10:00, the final report was due on 4 Dec at 10:00. All dates are fictitious.

### What should a small team prepare before a vulnerability incident happens?

Name a reporting lead and a deputy with access to ENISA's platform, know your national CSIRT, keep a signed SBOM of every release, publish security.txt and the CVD policy, and keep the runbook printed or outside affected systems.

### How do I triage a new vulnerability with the kit?

Check which versions contain the component in each SBOM, decide whether it is exploitable in your product and record it in VEX, then check for reliable evidence of exploitation, including the KEV catalog.

### Should we run a reporting drill before a real incident?

Yes, the kit suggests doing the drill once with the named lead and deputy, as the demo did on v1.1.0, so the 24 and 72-hour steps are familiar before they count.

### How long must a manufacturer provide security updates under the CRA?

Article 13(8) asks for a defined support period, at least 5 years unless the product is expected to be used for less. Setting it is outside the kit and is for the manufacturer and a lawyer.

### How do I know if my product is default, important or critical under the CRA?

Classification follows article 7 and Annexes III and IV; the kit does not decide it. The manufacturer should determine it with a lawyer, since it changes the conformity assessment route.

### Does the kit give my product CE marking or make it CRA compliant?

No, the kit helps you prepare but does not make a product comply with the law. Conformity assessment, the EU declaration and CE marking stay with the manufacturer and its lawyer.

### Why does the demo sign with a local key instead of Sigstore keyless?

The demo run happened outside GitHub Actions, so it used a local key generated on the fly, kept out of git, and no transparency log. The CI workflow is what uses keyless Sigstore signing.

### Is the smart thermostat in the demo a real product?

No, Termostato Coral and its company are fictional, and so are the dates. The vulnerabilities are real public advisories that Grype found in real package versions.

### Where do the CRA dates and deadlines on the page come from?

From the European Commission's CRA reporting and summary pages and its FAQ, opened on 2 Dec 2026. The EUR-Lex text could not be opened automatically because of an anti-bot challenge.

### Can I rerun the whole demo myself?

Yes, install the requirements and Syft, Grype and cosign, then run scripts/release.py to rebuild the 3 versions with SBOMs, scans, signatures, VEX, KEV check, drafts, CVD policy and security.txt.

### Can you set up the CRA kit in our CI and run a drill with us?

Yes, there is an implementation service linked from the page that installs the kit in your CI and runs a reporting drill. You can also write to jeremy@jeiperdservices.com.

### Is it urgent to buy a CRA compliance tool right now?

Not necessarily: reporting already applies, but the rest of the CRA applies from 11 Dec 2027, so there is time to prepare calmly, release by release.
