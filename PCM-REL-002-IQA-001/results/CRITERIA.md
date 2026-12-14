# Dictamen por criterio

Fuentes exactas: dirección D01–D08 blob `eb0b9c6475228a17e276ab636574bab1ca7267cb` y propuesta aprobada blob `15bd813d327e470ee81f21ed0c6a44555ff114c8`, ambas en `d178b2a20ea2f5b2bd57da862164f8087dc94e2a`. Encargo blob `4af478ca9fe90ad8a8a473ef50925a0655026e32` en `ea7f487ada93cdc53f83e960b21e5683934170b6`.

El encargo menciona AC01–AC12. La propuesta y la dirección fijadas contienen requisitos en texto y no asocian definiciones numeradas a esos IDs. La identidad de una matriz AC canónica queda **INCONCLUSIVE**. La segunda tabla presenta una asignación operativa AC01–AC12 de esta QA a los requisitos escritos, explícita y verificable. No se anexó una enumeración normativa nueva al producto.

| Dirección Owner | Dictamen | Evidencia |
| --- | --- | --- |
| D01 · Un producto modular autocontenido | PASS | Árbol completo de 17 archivos, 15 entradas de manifiesto, enlaces locales y preparación desde la carpeta sin herramientas de producto. |
| D02 · Perímetro de producto y separación del desarrollo | PASS | 7 M, 1 A, 5 D, 9 iguales. Retiro exacto de ZIP/sidecar, builder y dos pruebas. 17/17 iguales por las tres formas de entrega. |
| D03 · Herramienta operativa opcional y acotada | PASS | Checker y plantilla conservan bytes. 19/19 regresiones confirman manejo estructural; autoridad y prueba de efecto permanecen separadas. |
| D04 · A/B/C con reglas comunes | REVISE | Las rutas se distinguen y la ejecución autorizada es condicional. El retorno común deja ambiguos los desenlaces B sin adopción y C recuperación. Hallazgo F01. |
| D05 · Diagnóstico de gobierno y examen técnico focalizado | PASS | Guía §§1–2 distingue estado inexaminado y limita la revisión técnica a dependencias o incertidumbres que inciden en la decisión. |
| D06 · Completa, limitada o nula | REVISE | Selección, mapeo, invariantes y preservación están escritos. El retorno no resuelve los campos de pin/checkpoint para no adopción o uso limitado sin adopción formal. F01. |
| D07 · Usar autorización suficiente y aclarar lo material | PASS | Protocolo §16 y guía §§1–2 verifican cobertura real y limitan solicitudes a brechas materiales. Fixture y ACK real por separado. |
| D08 · Verificación equivalente y STOP acotado | REVISE | STOP y lectura segura claros. Los documentos del camino manual omiten la enumeración exacta de clasificación. F02. |

| ID de contraste QA | Dictamen | Requisito derivado y evidencia |
| --- | --- | --- |
| AC01 | PASS | Cadena exacta RD → sucesor, árbol, 17 modos regulares y delta autorizado, CUSTODY e INVENTORY. |
| AC02 | PASS | Manifiesto cerrado de 15 y cobertura separada de README/manifiesto; 41 enlaces internos resueltos y negativos de inventario, CUSTODY. |
| AC03 | PASS | 17 archivos iguales vía GitHub directo, instantánea fuente GitHub y carpeta local independiente; identidad al nivel de los archivos, CUSTODY. |
| AC04 | PASS | Lectura y borradores A/B/C con archivos entregados, sin usar Python, builder, origen ni red; acceso real exigible para publicación. OFFLINE_PREPARATION. |
| AC05 | PASS | A distingue proyecto nuevo confirmado, propuesta y gobierno autorizado con baseline ausente; ACK y condición de ausencia antes de crear. ENTRY_FIXTURE. |
| AC06 | REVISE | B diagnostica, permite completa/limitada/nula y protege procesos. Falta resultado y tratamiento inequívoco de pins cuando no se adopta. START_HERE §7, plantilla de retorno; F01. |
| AC07 | REVISE | C preserva pines e historial, UNKNOWN y asignaciones. Indicación de recuperación correcta en §2/MIGRATION, pero §6 no separa inequívocamente el readback de recuperación del checkpoint de adopción nuevo. F01. |
| AC08 | PASS | Estado/alcance desconocidos, autorización ausente/conflictiva y ACK ausente bloquean efectos dependientes. Grant suficiente reutilizable. Protocolo §§7,16; escenarios sintéticos. |
| AC09 | REVISE | D08 equivalente manual cubre forma salvo lista exacta de clasificación; chequeo obligatorio sin alternativa sigue deteniendo el efecto. F02; MANUAL_REVIEW. |
| AC10 | PASS | Protocolo §§0–15 idénticos incluyendo PQA-01/02, schema, ACK, autoridad, historial y separación aceptación/QA/integración. §16 añade reglas autorizadas y §17 cambia el enlace de guía. 19/19 regresiones RD fuera del producto. |
| AC11 | PASS | Actualización Git condicional con candidato distinto obsoleto rechazado, preservación de proceso/legado/UNKNOWN y lector fresco. Fixture local sintético, no equivalencia de todas las plataformas. |
| AC12 | PASS | VERSIONING_POLICY y protocolo §§3,6,17 separan payload exacto de decisión externa; canal de auditoría por pin disponible. Etapa posterior de aceptación/release pendiente de autoridad. |
