# Runbook de reporte CRA (art. 14) y gestión de vulnerabilidades

Para un equipo de 2 a 10 personas. Ayuda operativa, **no asesoría legal**: la clasificación del producto y la decisión
final de notificar las toma el fabricante con su asesoría. Fuentes: resumen de la Comisión sobre el reporte
(https://digital-strategy.ec.europa.eu/en/policies/cra-reporting) y FAQ de la Comisión sobre el CRA
(https://ec.europa.eu/newsroom/dae/redirection/document/122331).

## 0. Antes de que pase nada (preparación)
- [ ] Un responsable de reporte y un suplente, con acceso a la plataforma única de reporte (SRP) de ENISA.
- [ ] Saber cuál es el CSIRT del Estado miembro de su establecimiento principal en la UE.
- [ ] SBOM firmado de **cada** versión publicada (`releases/v*/`), para responder en minutos «¿qué versiones llevan X?».
- [ ] security.txt publicado y política CVD enlazada (`kit-salida/`).
- [ ] Este runbook impreso o fuera de los sistemas que podrían verse afectados.

## 1. Entrada: ¿qué llegó?
| Señal | Ejemplo | Siguiente paso |
|---|---|---|
| Hallazgo del escáner en CI | Grype marca PyYAML 5.3.1 Critical | Triaje (paso 2). **No** es reportable por sí solo |
| Reporte de investigador por el contacto CVD | correo a security@ | Acuse en ≤3 días hábiles; triaje |
| Pruebas de explotación | cliente, CSIRT, telemetría, informe de amenazas | **Arranca el reloj**: anote la hora UTC en que tuvo conocimiento |

La FAQ de la Comisión aclara que una vulnerabilidad reportada de buena fe sin pruebas de explotación maliciosa no es
«explotada activamente» y no obliga a notificar (se puede notificar de forma voluntaria, art. 15).

## 2. Triaje (mismo día)
1. ¿Qué versiones la llevan? → busque el componente en los SBOM de cada versión.
2. ¿Es explotable en nuestro producto? → registre la conclusión en VEX (`affected`, `not_affected` con justificación,
   `under_investigation`, `fixed`). No marque `not_affected` sin análisis.
3. ¿Hay **pruebas fiables** de explotación por un actor malicioso? ¿Está en el catálogo CISA KEV? (el kit lo consulta).
4. ¿Es un **incidente grave** que afecta a la seguridad del producto? → mismo reloj, informe final en un mes.

## 3. Reloj de reporte (solo si hay explotación activa o incidente grave)
| Paso | Plazo | Pieza del kit |
|---|---|---|
| Alerta temprana | 24 h desde el conocimiento | `plantillas/reporte/ALERTA-TEMPRANA-24H.md` |
| Notificación | 72 h desde el conocimiento | `plantillas/reporte/NOTIFICACION-72H.md` |
| Informe final (vulnerabilidad) | ≤14 días después de que haya medida correctora | `plantillas/reporte/INFORME-FINAL.md` |
| Informe final (incidente grave) | 1 mes desde la notificación de 72 h | `plantillas/reporte/INFORME-FINAL.md` |

`kitcra.plazos.plazos()` y el reloj de la web calculan las fechas exactas en UTC. Todo se presenta **solo** por la SRP
de ENISA; el kit no envía nada. Según el resumen de la Comisión, las microempresas y pequeñas empresas no pueden ser
multadas por no cumplir el plazo de 24 h; el resto de plazos sí aplica.

## 4. Corrección y aviso
- Versión corregida → su SBOM firmado lo demuestra (en el ejemplo: v1.2.0 vuelve a PyYAML 6.0.2).
- VEX de la nueva versión con `fixed`; aviso público a usuarios con versiones afectadas y qué hacer.
- Actualizaciones de seguridad gratuitas y distribuidas de forma segura (artefactos firmados).

## 5. Cierre
- Fila del registro (`kit-salida/registro-vulnerabilidades.json`) en `corregida`, con evidencia.
- Revisión de 30 minutos: qué falló, qué cambia en CI (p. ej., bloquear releases con Critical).

## Simulacro incluido
`python scripts/release.py` publica tres versiones del «Termostato Coral (demo)»; la v1.1.0 siembra PyYAML 5.3.1
(GHSA-8q59-q68h-6hv4 / CVE-2020-14343). El kit la detecta, comprueba que **no** está en CISA KEV (por eso, en la vida
real, no sería obligatorio notificarla) y, como simulacro, supone pruebas de explotación el 12 nov 2026 09:00 UTC y genera
los tres borradores con sus plazos en `kit-salida/reporte-simulacro/`.
