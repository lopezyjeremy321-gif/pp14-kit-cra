---
title: "Kit CRA para fabricantes pequeños | Jeiperd"
description: "Kit abierto del Reglamento de Ciberresiliencia: SBOM firmados en CI, escaneo, VEX, security.txt y borradores de reporte 24/72 h. Descárguelo en GitHub."
url: "https://pp14-kit-cra.vercel.app/es/kit-cra/"
lang: "es"
updated: "2026-12-04"
---

## Fechas que importan

- **10 dic 2024**Entra en vigor el CRA.
- **11 jun 2026**Aplican las normas sobre organismos de evaluación de la conformidad (capítulo IV).
- **11 sep 2026**Los fabricantes deben reportar vulnerabilidades explotadas activamente e incidentes graves, también de productos puestos en el mercado antes de diciembre de 2027 (art. 69.3).
- **11 dic 2027**Aplica todo lo demás: requisitos esenciales, gestión de vulnerabilidades, conformidad, marcado CE.

El reporte ya rige; lo demás es preparación: hay tiempo para hacerlo con calma, versión a versión.

## Obligación → pieza del kit

Qué le da el kit para cada obligación. Lo marcado «fuera del kit» lo decide el fabricante con su abogado: el kit no lo decide.

Obligación → pieza del kit
| Referencia | Obligación | Pieza del kit y evidencia | Estado en la demo |
| `Annex I, Part II (1)` | SBOM legible por máquina en cada versión | releases/v*/sbom.cdx.json, sbom.spdx.json | cubierto |
| `Annex I, Part II (2)` | Vulnerabilidades de componentes identificadas y registradas | kit-salida/registro-vulnerabilidades.json | cubierto |
| `Annex I, Part II (7)` | Actualizaciones distribuidas de forma segura (artefactos firmados) | releases/v*/*.sigstore.json + releases/cosign.pub | cubierto |
| `Annex I, Part II (5)` | Política de divulgación coordinada de vulnerabilidades | kit-salida/POLITICA-CVD.en.md, .es.md | cubierto |
| `Annex I, Part II (6)` | Dirección de contacto para reportes (security.txt) | kit-salida/security.txt | cubierto |
| `Annex I, Part II (4)` | Avisos sobre vulnerabilidades corregidas (VEX + aviso) | releases/v*/vex.openvex.json | cubierto |
| `Art. 14` | Borradores 24 h / 72 h / final y un simulacro | kit-salida/reporte-simulacro/ | cubierto |
| `Art. 13(8)` | Periodo de soporte definido (mínimo 5 años salvo uso más corto) | — | fuera del kit |
| `Art. 7, Annex III-IV` | Clasificación del producto (por defecto, importante, crítico) | — | fuera del kit |
| `Art. 13(2)` | Evaluación de riesgos de ciberseguridad | — | fuera del kit |
| `Art. 28, 32` | Evaluación de conformidad, declaración UE, marcado CE | — | fuera del kit |

## Lo que produjo la ejecución

HerramientasSyft 1.57.2 · Grype 0.122.1 · cosign v3.1.6

Versiones publicadas3 (v1.0.0, v1.1.0, v1.2.0) · 6 SBOM firmados, 6 firmas verificadas

Vulnerabilidad sembradapyyaml 5.3.1 · GHSA-8q59-q68h-6hv4 (CVE-2020-14343) · Critical · solo en v1.1.0, corregida en v1.2.0

¿En el catálogo CISA KEV?no (catálogo 2026.11.30, 1810 CVE)

Registro de vulnerabilidades10 filas: 1 corregida, 9 abiertas en dependencias de Express y zod (VEX «under_investigation», sin triaje)

security.txt (RFC 9116)válido · demo + el de este sitio

Borradores del simulacro3 · sin campos vacíos

## Reloj de reporte

Indique cuándo tuvo conocimiento de una vulnerabilidad explotada activamente o de un incidente grave. Horas en UTC. Se calcula en su navegador; no se envía nada. Ayuda de cálculo, no asesoría legal.

Alerta temprana—

Notificación—

Informe final—

El informe final se cuenta desde—

## Úselo

- Copie docs/ci/release-cra.yml a .github/workflows/ de su repo: cada tag v* genera los SBOM, el escaneo, firmas Sigstore sin claves y sube los archivos al release.
- Genere su security.txt y su política CVD con kitcra (Python) y publíquelos en /.well-known/security.txt.
- Imprima el runbook de reporte, nombre un responsable y un suplente y haga el simulacro una vez.
- Mantenga al día el registro y los VEX: responden «¿qué versiones están afectadas?» en minutos.

### Archivos de la ejecución de demostración

- [SBOM CycloneDX v1.1.0](https://pp14-kit-cra.vercel.app/releases/v1.1.0/sbom.cdx.json)
- [SBOM SPDX v1.1.0](https://pp14-kit-cra.vercel.app/releases/v1.1.0/sbom.spdx.json)
- [Firma (bundle Sigstore)](https://pp14-kit-cra.vercel.app/releases/v1.1.0/sbom.cdx.json.sigstore.json)
- [Clave pública cosign](https://pp14-kit-cra.vercel.app/releases/cosign.pub)
- [VEX v1.1.0](https://pp14-kit-cra.vercel.app/releases/v1.1.0/vex.openvex.json)
- [VEX v1.2.0](https://pp14-kit-cra.vercel.app/releases/v1.2.0/vex.openvex.json)
- [Borrador alerta 24 h](https://pp14-kit-cra.vercel.app/kit-salida/reporte-simulacro/ALERTA-TEMPRANA-24H.md)
- [Borrador notificación 72 h](https://pp14-kit-cra.vercel.app/kit-salida/reporte-simulacro/NOTIFICACION-72H.md)
- [Borrador informe final](https://pp14-kit-cra.vercel.app/kit-salida/reporte-simulacro/INFORME-FINAL.md)
- [security.txt (demo)](https://pp14-kit-cra.vercel.app/kit-salida/security.txt)
- [security.txt de este sitio](https://pp14-kit-cra.vercel.app/.well-known/security.txt)
- [Política CVD (demo)](https://pp14-kit-cra.vercel.app/kit-salida/POLITICA-CVD.es.md)
- [Runbook de reporte](https://pp14-kit-cra.vercel.app/docs/RUNBOOK-REPORTE.md)
- [Workflow de GitHub Actions](https://pp14-kit-cra.vercel.app/docs/ci/release-cra.yml)

¿Lo quiere implantado en su CI y con un simulacro? Vea el servicio de implantación. [Servicio de preparación CRA](https://n17-servicio-kit-cra.vercel.app/es/cra/)

## Límites

- El kit no hace que un producto cumpla la ley ni es asesoría legal. La clasificación del producto, la evaluación de riesgos y la de conformidad las hace el fabricante con un abogado.
- Nunca se envía nada a ENISA: los reportes son borradores que una persona aprueba y sube por la plataforma única de reporte.
- La demo firma con una clave local y sin registro de transparencia; el workflow de CI usa firma Sigstore sin claves.
- El producto, la empresa y las fechas son ficticios. Las vulnerabilidades son avisos públicos reales que Grype encontró en versiones reales de paquetes.
- No pude abrir el texto de EUR-Lex de forma automática (desafío anti-bots); fechas y plazos salen de las páginas y la FAQ de la Comisión enlazadas abajo.

## Fuentes

- [Comisión · obligaciones de reporte del CRA](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting)
- [Comisión · resumen del CRA](https://digital-strategy.ec.europa.eu/en/policies/cra-summary)
- [Comisión · preguntas frecuentes del CRA (PDF)](https://ec.europa.eu/newsroom/dae/redirection/document/122331)
- [Reglamento (UE) 2024/2847 en EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32024R2847)
- [RFC 9116 · security.txt](https://www.rfc-editor.org/rfc/rfc9116)
- [Catálogo CISA de vulnerabilidades explotadas](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [Syft](https://github.com/anchore/syft)
- [Grype](https://github.com/anchore/grype)
- [cosign (Sigstore)](https://github.com/sigstore/cosign)
- [OpenVEX](https://github.com/openvex/spec)

## Preguntas frecuentes

### ¿El kit del Reglamento de Ciberresiliencia es de código abierto y puedo usarlo en mi producto?

Sí, el kit está en GitHub con licencia MIT. Copia su workflow de GitHub Actions a su repo y genera su security.txt y su política CVD con kitcra (Python).

### ¿Qué genera el kit CRA en cada versión de mi producto?

Cada tag v* genera los SBOM CycloneDX y SPDX, un escaneo de vulnerabilidades y firmas Sigstore sin claves, y sube los archivos al release. También mantiene un registro de vulnerabilidades y archivos VEX que dicen qué versiones están afectadas.

### ¿El kit CRA envía por mí los reportes de vulnerabilidades a ENISA?

No, nunca se envía nada a ENISA. El kit genera borradores de 24 h, 72 h e informe final que una persona aprueba y sube por la plataforma única de reporte.

### ¿En cuánto tiempo debo enviar la alerta temprana de una vulnerabilidad explotada activamente según el CRA?

En 24 horas desde que tuvo conocimiento, seguida de la notificación a las 72 horas y un informe final; el reporte rige desde el 11 sep 2026. El reloj de reporte de la página calcula esas fechas en su navegador y es una ayuda de cálculo, no asesoría legal.

### ¿Qué obligaciones del Reglamento de Ciberresiliencia no cubre el kit?

Quedan fuera el periodo de soporte, la clasificación del producto, la evaluación de riesgos de ciberseguridad y la evaluación de conformidad con la declaración UE y el marcado CE. Eso lo hace el fabricante con un abogado, y el kit no es asesoría legal.

### ¿Se probó el kit CRA con versiones de un producto real?

Se ejecutó sobre tres versiones de un termostato inteligente ficticio, con una dependencia rota a propósito en la v1.1.0 que el escaneo detectó. El producto y la empresa son ficticios, pero las vulnerabilidades son avisos públicos reales que encontró Grype.

### ¿Para quién está pensado el kit de preparación para el CRA?

Para pequeños estudios de software e IoT que venden en la UE y necesitan SBOM, gestión de vulnerabilidades y un plan de reporte sin un equipo de seguridad dedicado. El runbook supone un equipo de 2 a 10 personas.

### ¿Cuándo entró en vigor el Reglamento de Ciberresiliencia y cuándo aplica por completo?

Entró en vigor el 10 dic 2024. El reporte de vulnerabilidades explotadas activamente e incidentes graves aplica desde el 11 sep 2026, y lo demás, incluidos los requisitos esenciales y el marcado CE, desde el 11 dic 2027.

### ¿El deber de reporte del CRA aplica a productos que vendí antes de diciembre de 2027?

Sí, según las páginas de la Comisión citadas en el sitio, la obligación de reporte desde el 11 sep 2026 también cubre productos puestos en el mercado antes (artículo 69.3). Esto no es asesoría legal.

### ¿Qué pasa el 11 jun 2026 con el CRA?

Empiezan a aplicar las normas sobre los organismos de evaluación de la conformidad (capítulo IV). Para un fabricante pequeño, las fechas más urgentes son el reporte desde el 11 sep 2026 y lo demás desde el 11 dic 2027.

### ¿Cuándo vence el informe final de una vulnerabilidad explotada activamente?

A más tardar 14 días después de que haya una medida correctora o de mitigación. Para un incidente grave, el informe final vence un mes después de la notificación de 72 horas.

### ¿Dónde se presentan los reportes de vulnerabilidades del CRA?

En la plataforma única de reporte de ENISA, dirigidos al CSIRT del Estado miembro donde el fabricante tiene su establecimiento principal en la UE. El kit prepara borradores pero nunca los envía.

### ¿Hay que reportar a ENISA cada vulnerabilidad que encuentra el escáner?

No, un hallazgo del escáner no es reportable por sí solo. El reloj de 24 y 72 horas arranca cuando tiene conocimiento de pruebas fiables de que una vulnerabilidad se explota activamente, o de un incidente grave.

### ¿Una vulnerabilidad reportada de buena fe por un investigador cuenta como explotada activamente?

Según la FAQ de la Comisión citada en el runbook, no: sin pruebas de explotación maliciosa no se considera explotada activamente, aunque se puede notificar de forma voluntaria por el artículo 15. Esto no es asesoría legal.

### ¿Una empresa pequeña puede ser multada por no enviar a tiempo la alerta temprana de 24 horas?

Según el resumen de la Comisión citado en el runbook, las microempresas y pequeñas empresas no pueden ser multadas por incumplir el plazo de 24 horas, pero los demás plazos sí aplican. Esto no es asesoría legal.

### ¿Qué es un SBOM y por qué lo pide el CRA?

Un SBOM (lista de materiales de software) es una lista legible por máquina de los componentes de un producto. El CRA lo pide al fabricante (anexo I, parte II) para saber rápido qué versiones llevan un componente vulnerable.

### ¿Por qué el kit genera SBOM tanto en CycloneDX como en SPDX?

Son los dos formatos de SBOM más usados, y distintos clientes y herramientas piden uno u otro; Syft genera ambos a partir de la misma versión.

### ¿Qué herramientas usa el kit para generar, escanear y firmar los SBOM?

Syft para los SBOM, Grype para el escaneo de vulnerabilidades y cosign de Sigstore para las firmas. La ejecución usó Syft 1.57.2, Grype 0.122.1 y cosign 3.1.6, descargados de sus releases oficiales con el SHA-256 comprobado.

### ¿Qué significa firmar sin claves con Sigstore en el workflow de GitHub?

El workflow firma con una identidad de corta duración que da el OIDC de GitHub en lugar de una clave privada permanente que haya que custodiar, y cualquiera puede verificar el paquete de firma adjunto al release.

### ¿Para qué sirve firmar los SBOM?

La firma prueba que el SBOM no se alteró desde la publicación. En la ejecución de prueba las 6 firmas verificaron, y un SBOM alterado a propósito no pasó la verificación.

### ¿El workflow de GitHub detiene una versión con una vulnerabilidad crítica?

Sí, el paso de Grype está configurado para fallar si encuentra una vulnerabilidad Critical, así el problema se ve antes de publicar la versión.

### ¿Cómo añado el kit CRA a mi propio repositorio?

Copie el workflow de release a .github/workflows/ de su repo; cada tag v* generará los SBOM, el escaneo y las firmas y los subirá al release. El security.txt y la política CVD salen de kitcra en Python.

### ¿Qué es un archivo VEX y cómo lo usa el kit?

VEX (Vulnerability Exploitability eXchange) indica si una versión del producto está realmente afectada por una vulnerabilidad conocida. El kit escribe un archivo OpenVEX por versión, para responder en minutos qué versiones están afectadas.

### ¿Qué estados de VEX debo usar después del triaje?

affected, not_affected con justificación, under_investigation o fixed. El runbook advierte que nunca se marque not_affected sin un análisis que lo respalde.

### ¿Qué vulnerabilidad se sembró en la demo y se detectó?

PyYAML 5.3.1 en la v1.1.0, con el aviso GHSA-8q59-q68h-6hv4 (CVE-2020-14343, Critical). El escaneo la marcó solo en la v1.1.0 y se corrigió en la v1.2.0 volviendo a PyYAML 6.0.2.

### ¿La vulnerabilidad sembrada de PyYAML habría que reportarla según el CRA en la vida real?

Probablemente no por sí sola: el kit consultó el catálogo KEV de CISA (2026.11.30) y CVE-2020-14343 no está, así que no había pruebas de explotación activa. El reporte se hizo como simulacro.

### ¿Por qué el kit consulta el catálogo KEV de CISA?

Porque KEV lista vulnerabilidades que se sabe que se explotan en ataques reales, una señal útil para decidir si hay pruebas de explotación activa; es un dato para el triaje, no el criterio legal.

### ¿Qué otras vulnerabilidades encontró el escaneo real en el producto demo?

Nueve hallazgos en dependencias de Express y zod, 3 High, 4 Medium y 2 Low, presentes en las tres versiones. Su estado VEX es under_investigation porque no se triaron.

### ¿Qué contiene el registro de vulnerabilidades del kit?

Una fila por vulnerabilidad y versión afectada; en la demo tenía 10 filas, 1 corregida y 9 abiertas, para que el equipo vea el estado de cada hallazgo a lo largo del tiempo.

### ¿Qué es una política de divulgación coordinada de vulnerabilidades?

Es un documento público que explica cómo reportar problemas de seguridad de su producto, qué hace usted con el reporte y qué puede esperar quien lo envía. El CRA pide al fabricante tener una (anexo I, parte II).

### ¿Qué plazos de respuesta propone la plantilla de política CVD?

Acuse de recibo en 3 días hábiles, primera evaluación en 10 días hábiles y corrección o mitigación en 90 días, antes si se está explotando. Son un punto de partida para adaptar a su equipo.

### ¿La plantilla de política CVD incluye puerto seguro para investigadores?

Sí, se compromete a no emprender acciones legales contra investigadores de buena fe que sigan la política, solo respecto de las acciones del propio fabricante. Es una plantilla para adaptar con su asesoría jurídica.

### ¿Qué es security.txt y dónde debo publicarlo?

Es un pequeño archivo de texto definido en el RFC 9116 que indica a los investigadores cómo contactarle por temas de seguridad. Va en /.well-known/security.txt de su sitio web.

### ¿El kit valida mi archivo security.txt?

Sí, kitcra lo genera y lo valida según el RFC 9116; tanto el de la demo como el que sirve este sitio pasaron.

### ¿Por qué el archivo security.txt lleva una fecha Expires?

El RFC 9116 la exige para que no se confíe para siempre en datos de contacto viejos. El archivo generado recuerda revisarlo antes de esa fecha.

### ¿Qué contienen los borradores de 24 horas, 72 horas e informe final?

Plantillas con los campos que pide cada etapa, rellenadas para el simulacro; la demo produjo 3 borradores sin campos vacíos, listos para que una persona los revise y los presente.

### ¿Cómo funciona el reloj de reporte de la página?

Elige vulnerabilidad explotada activamente o incidente grave, indica en UTC cuándo tuvo conocimiento y, si quiere, cuándo hubo corrección o se envió la notificación de 72 horas, y calcula los plazos en su navegador sin enviar nada.

### ¿Qué plazos salieron en el simulacro de reporte?

Conocimiento el 12 nov a las 09:00 UTC: alerta temprana hasta el 13 nov 09:00 y notificación hasta el 15 nov 09:00; con la corrección publicada el 20 nov a las 10:00, el informe final vencía el 4 dic a las 10:00. Todas las fechas son ficticias.

### ¿Qué debe preparar un equipo pequeño antes de que ocurra un incidente de vulnerabilidad?

Nombrar un responsable de reporte y un suplente con acceso a la plataforma de ENISA, saber cuál es su CSIRT nacional, tener un SBOM firmado de cada versión, publicar security.txt y la política CVD, y guardar el runbook impreso o fuera de los sistemas afectados.

### ¿Cómo hago el triaje de una vulnerabilidad nueva con el kit?

Busque qué versiones llevan el componente en cada SBOM, decida si es explotable en su producto y regístrelo en VEX, y luego compruebe si hay pruebas fiables de explotación, incluido el catálogo KEV.

### ¿Conviene hacer un simulacro de reporte antes de un incidente real?

Sí, el kit sugiere hacer el simulacro una vez con el responsable y el suplente, como se hizo en la demo con la v1.1.0, para que los pasos de 24 y 72 horas sean conocidos antes de que cuenten.

### ¿Cuánto tiempo debe dar actualizaciones de seguridad un fabricante según el CRA?

El artículo 13(8) pide un periodo de soporte definido, de al menos 5 años salvo que el uso previsto sea más corto. Fijarlo queda fuera del kit y le corresponde al fabricante con un abogado.

### ¿Cómo sé si mi producto es por defecto, importante o crítico según el CRA?

La clasificación sigue el artículo 7 y los anexos III y IV; el kit no la decide. El fabricante debe determinarla con un abogado, porque cambia la vía de evaluación de la conformidad.

### ¿El kit da el marcado CE a mi producto o hace que cumpla el CRA?

No, el kit ayuda a prepararse pero no hace que un producto cumpla la ley. La evaluación de la conformidad, la declaración UE y el marcado CE siguen en manos del fabricante y su abogado.

### ¿Por qué la demo firma con una clave local y no con Sigstore sin claves?

La ejecución de la demo se hizo fuera de GitHub Actions, así que usó una clave local generada al vuelo, fuera de git, y sin registro de transparencia. El workflow de CI es el que firma sin claves con Sigstore.

### ¿El termostato inteligente de la demo es un producto real?

No, Termostato Coral y su empresa son ficticios, igual que las fechas. Las vulnerabilidades sí son avisos públicos reales que Grype encontró en versiones reales de paquetes.

### ¿De dónde salen las fechas y plazos del CRA que muestra la página?

De las páginas de la Comisión Europea sobre el reporte y el resumen del CRA y de su FAQ, abiertas el 2 dic 2026. El texto de EUR-Lex no se pudo abrir de forma automática por un desafío anti-bots.

### ¿Puedo repetir yo mismo toda la demo?

Sí, instale los requisitos y Syft, Grype y cosign, y ejecute scripts/release.py para rehacer las 3 versiones con SBOM, escaneos, firmas, VEX, consulta KEV, borradores, política CVD y security.txt.

### ¿Puede implantar el kit CRA en nuestro CI y hacer un simulacro con nosotros?

Sí, hay un servicio de implantación enlazado en la página que instala el kit en su CI y hace un simulacro de reporte. También puede escribir a jeremy@jeiperdservices.com.

### ¿Es urgente comprar ahora una herramienta de cumplimiento del CRA?

No necesariamente: el reporte ya rige, pero el resto del CRA aplica desde el 11 dic 2027, así que hay tiempo para prepararse con calma, versión a versión.
