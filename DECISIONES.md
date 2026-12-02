# DECISIONES · PP14

| Fecha | Decisión | Por qué |
|---|---|---|
| 2026-12-02 | Slug `pp14-kit-cra` (el prompt decía `pp16-kit-cra`). | La lista auditada lo numera P14; la tarea pide ese slug. |
| 2026-12-02 | Ajuste de la lista auditada aplicado: el reporte aplica desde el 11 sep 2026 y el resto el 11 dic 2027; se presenta como **preparación, no compra urgente**. | `LISTA-40-AUDITADA.md` (fila P14). |
| 2026-12-02 | Fechas y plazos confirmados en páginas oficiales abiertas: https://digital-strategy.ec.europa.eu/en/policies/cra-reporting, https://digital-strategy.ec.europa.eu/en/policies/cra-summary y la FAQ de la Comisión https://ec.europa.eu/newsroom/dae/redirection/document/122331 (art. 69.3, soporte mínimo 5 años art. 13.8, CVD y contacto en anexo I parte II, exclusiones art. 2). | Requisito de la tarea. EUR-Lex devolvió un desafío anti-bots (AWS WAF) a la descarga automática: no lo eludí. |
| 2026-12-02 | Las multas (hasta €15 M o 2,5 %) **no** salen en la web: solo pude verlas en fuentes secundarias, no en una oficial que abriera. | Regla de no publicar cifras sin fuente abierta. |
| 2026-12-02 | Numeración del anexo I parte II (1)…(7) tomada del texto mostrado en european-cyber-resilience-act.com (sitio privado, texto de la propuesta). La FAQ oficial confirma CVD y contacto. | Verificar con EUR-Lex a mano (PENDIENTES). |
| 2026-12-02 | Herramientas: Syft 1.57.2, Grype 0.122.1 (Apache-2.0, Anchore) y cosign 3.1.6 (Apache-2.0, Sigstore), descargadas con `gh release download` de sus repos oficiales, SHA-256 comprobado contra sus checksums, en `D:/ClaudeBrain/apps/cra-tools`. Base de datos de Grype (~1 GB descomprimida) de grype.anchore.io. | Permiso de instalaciones abiertas. Syft en vez de cdxgen: un solo binario genera CycloneDX y SPDX. |
| 2026-12-02 | Vulnerabilidad sembrada: PyYAML 5.3.1 en el firmware de la v1.1.0 (CVE-2020-14343). | Paquete real con aviso público Critical; la v1.2.0 lo corrige y permite calcular el informe final. |
| 2026-12-02 | El simulacro **supone** pruebas de explotación (la CVE no está en CISA KEV) y lo dice en cada borrador («SIMULACRO · NO ENVIAR»). | El art. 14 solo obliga con explotación activa; sería engañoso presentarlo como reporte real. |
| 2026-12-02 | Los 9 hallazgos reales en dependencias de Express/zod se dejan visibles y como VEX `under_investigation`. | Honestidad: no se triaron; no se afirma `not_affected` sin análisis. |
| 2026-12-02 | Firma local con clave cosign generada al vuelo (`.claves/`, fuera de git) y `--tlog-upload=false`; el workflow de CI usa firma sin claves (OIDC). | No crear cuentas ni subir nada a registros públicos desde aquí. |
| 2026-12-02 | Licencia MIT (el prompt decía Apache-2.0). | El brief común exige MIT en todos los repos. Jeremy puede cambiarla. |
| 2026-12-02 | Fuentes: Familjen Grotesk y Spline Sans Mono (Fontsource, OFL-1.1). | No están en la lista de ya usadas. |
| 2026-12-02 | El sitio publica su propio `/.well-known/security.txt` y `/politica-cvd/` con el correo de la marca. | Demostrar el kit sobre algo real y propio. |
| 2026-12-02 | Revisión de los borradores: Claude (delegado por Jeremy en el chat, 2026-12-02). | Permiso de revisiones delegadas. |
