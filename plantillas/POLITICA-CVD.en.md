# Coordinated vulnerability disclosure policy · {producto}

**Manufacturer:** {fabricante} · **Version of this policy:** {version} · **Last reviewed:** {fecha}

We want to hear about security problems in {producto}. This policy explains how to report one, what we do with it and
what you can expect from us. It is part of our vulnerability handling process (see Annex I, Part II of the EU Cyber
Resilience Act, Regulation (EU) 2024/2847, which asks manufacturers to have a coordinated vulnerability disclosure policy
and a contact address for reports).

## How to report
- Email **{contacto}** (machine-readable contact: `{securitytxt}`).
- Languages: {idiomas}.
- Include: affected product and version, steps to reproduce, impact you observed, and whether you believe it is being
  exploited by someone else right now.
- Encrypted reports: {cifrado}

## What we commit to
| Step | Target |
|---|---|
| Acknowledge your report | {acuse} business days |
| First assessment (valid? severity?) | {triaje} business days |
| Fix or mitigation for confirmed issues | {correccion} days, sooner if exploited |
| Public advisory | when a fix is available, coordinated with you |

If we have reliable evidence that a vulnerability is being **actively exploited**, we notify the competent CSIRT through
ENISA's Single Reporting Platform as Article 14 of the CRA requires (early warning within 24 hours, notification within
72 hours). We will tell you that we did so, without sharing your personal data unless you agree.

## Safe harbour
If you act in good faith, follow this policy, avoid privacy violations, data destruction and service disruption, and give
us reasonable time to fix before disclosing, we will not take legal action against you for your research and we will
ask others not to. This statement covers our own claims only; we cannot waive the rights of third parties.

## Out of scope
- Social engineering of our staff, physical attacks, denial of service.
- Third-party services we do not operate (report those to their owners; we can help coordinate).
- Reports produced only by automated scanners with no demonstrated impact.

## Credit
With your permission we credit you in the advisory{agradecimientos}.

*Template from kit-cra (https://github.com/lopezyjeremy321-gif/pp14-kit-cra). It is a starting point, not legal advice:
adapt it with your legal counsel.*
