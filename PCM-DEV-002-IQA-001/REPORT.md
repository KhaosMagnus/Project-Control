# PCM-DEV-002-IQA-001 · Dictamen independiente del bootstrap portable MVP

**REVISE · Corrección focalizada del contrato de transferencia.** El ZIP es íntegro y reproducible. El bootstrap de gobierno se completó en el fixture Git vacío con publicación condicional y recuperación por un lector nuevo. Dos reglas de transferencia requieren precisión antes de la aceptación del incremento: el encadenamiento de una asignación entre instancias y el registro del acuse antes de la acción material. El resultado de esta QA corresponde exclusivamente al candidato D y a su fuente S.

| Campo | Identidad verificada |
| --- | --- |
| Proyecto y función | PROJECT_CONTROL_MASTER · PCM-PQA-001 / INDEPENDENT_PORTABLE_QA |
| Transferencia recibida y destinatario | PCM-DEV-002-IQA-001-T01 · retorno a PCM-003 / CONTROL_COORDINATOR |
| Gobierno | `b69aeea5c718135bf2501d9eccd49c624e5f94f3` · rama de control observada en esa revisión |
| Encargo | Blob `76a6db2010dabfed42e47a1ec548c0991b9ec40c` · 6.807 bytes · SHA-256 `9d1ef8aea28a8a32dcd16be02e5b420285336afeb3ca60043e3737288370cde4` |
| Autoridad | PCM-003-AUTHREQ-001 §§5–7, commit `e3c2b7dd26c1ce4959952a52770b6432c9513a84`, blob `16262e86a1c99a2570b1db3807d18270ca7e2519`; PCM-003-AUTHREQ-002, commit `d33be86656b4dc61cf008734d803833238be87f7`, blob `24db19c8240ffc35a4573e765dc045a1f0e6d4ec` |
| D · distribución | `43ec0c0ea6e3b39b86bbd2c2c3b8799b1d687740` · árbol `44b71599063e43cc28c244134f9686778fab8b75` |
| S · fuente de build | `e056e2dc33435eb14981f57c0d19faeae01de85d` · árbol `c206a563d4dfe1c9e9b771d44e22e13abcab158f` · único padre de D |
| Base de desarrollo | `0c7936bc0e4f5f7aa3fd41c7699acbec3ee1ba8e` · único padre de S |
| ZIP en D | Blob `fe27152a89f33e47d301dece238aa992f057cd0d` · 78.271 bytes · SHA-256 `016009201d3f6e0334778846bbf94cb942a507bc80da4b732da4d9076aba2f98` |
| Protocolo candidato en S | Blob `1f42462c4bbd8de6e7d1fbf00654e3878d7e6c8c` · SHA-256 `abdaed11fcc406d7e84fecae26be6557f77533fcd63df271a4a9107c3dc1614a` |

Independencia funcional declarada. Esta instancia carece de contribuciones previas al candidato y ejecutó sus propios contrastes y fixture. La cuenta visible del conector es `KhaosMagnus` (GitHub ID `328893145`), también atribuida a S y D. La separación física de identidades sigue **NOT_VERIFIED**, según el registro del rol. La autoridad efectiva para esta QA proviene de los dos grants fijados y del despacho del encargo registrado. El acuse se dio antes de las pruebas materiales, y el JSON adjunto documenta ese acuse para PCM-003.

### Resultado por área

| Área | Dictamen | Evidencia |
| --- | --- | --- |
| 1. Custodia y alcance | PASS | Verifiqué ascendencia, árboles, 18 rutas de S y dos adiciones en D; los originales v1.0, R1–R8 y ENF conservan sus blobs. Los ocho archivos del manifiesto del autor coinciden. Revisé 16 encabezados locales y centrales, CRC, orden, modos, fechas, ausencia de comentarios y extras, sidecar y manifiesto. Comparé los 15 miembros de payload con bytes Git de S. |
| 2. Reproducibilidad | PASS en toolchain ensayado | Dos worktrees limpios, detached en S, dos destinos nuevos. Ambos builds idénticos entre sí y al ZIP de D mediante comparación de bytes. Cada sidecar y manifiesto pasó. Suite en S 53/53: 15 builder, 15 transferencia y 23 ENF histórico. D solo agrega distribución y sidecar. |
| 3. Usabilidad | PASS en Git local sintético | Git bare vacío, autoridad e identidades sintéticas, cuatro registros completados desde plantillas, copia exacta del protocolo, tres stores configurados y baseline de producto sinceramente ausente. Creación y actualización guardadas, readback y rechazo por expectativa obsoleta. Un lector nuevo recuperó el estado y la ruta a partir de Git. |
| 4. Transferencia unificada | REVISE | ASSIGNMENT, ACK, REPORT e IMPROVEMENT del fixture procesados con el mismo contrato. T01 real y ACK de autor comprobaron estructura y referencias. El caso real T03 tiene recibo y originales verificables, pero faltó su JSON íntegro para una reproducción semántica exacta. PQA-01 y PQA-02 detallan los cambios requeridos. |
| 5. Portabilidad y límites | PASS para el alcance incremental | La prueba usa nombres locales independientes. El paquete exige decisión explícita del adoptante, mantiene autoridades diferenciadas, custodia privada por vía aprobada, depósito aditivo y migración manual que preserva continuidad y estados UNKNOWN. |
| 6. Preparación de integración | PENDIENTE | Correcciones focalizadas, revisión del nuevo pin y decisión Owner. Reglas activas de PR en main y elegibilidad independiente GitHub pendiente de acreditación en esta QA. Aplican las reglas ordinarias de GitHub. |

### Hallazgos materiales y cierre requerido

**PQA-01 · MEDIA · Correlación de una nueva asignación a un informe anterior.** La plantilla `templates/TRANSFER_ENVELOPE.md` indica invertir origen y destino para una respuesta. El §7 no diferencia una respuesta directa de una nueva asignación enlazada con `reply_to`. El caso real del encargo es `PCM-DEV-002-IQA-001-T01`, de PCM-003 a PCM-PQA-001, enlazado a `PCM-DEV-002-T03`, de PCM-DEV-001 a PCM-003. Invertir los extremos del REPORT apuntaría al desarrollador, excluyendo el destino de QA registrado. El checker estructural admite la asignación tal como llegó; el conflicto aparece al interpretar la regla de encaminamiento. El criterio de cierre es definir el sentido del vínculo causal para un encargo sucesor, restringir la inversión a la clase de respuesta directa que corresponda y fijar un ejemplo y dos pruebas: ACK/REPORT invertidos y nueva asignación a un rol diferente. Puede conservarse el mismo esquema.

**PQA-02 · MEDIA · Momento del acuse ante efectos materiales.** El §7 del v1.0 congelado exigía acusar recibo antes de la acción material. El sucesor exige verificación y registro del recibo, pero pierde el requisito explícito de orden. La plantilla permite reconocer que el recibo sigue a la lectura, y carece de una condición expresa que lo sitúe antes del primer efecto. Separar verificación de lectura, acuse registrado y acción material en el contrato normativo, con STOP del efecto cuando falta verificación o recibo. Una prueba documental de secuencia es suficiente para este MVP. El hallazgo concierne a la regla escrita; esta QA dio acuse temprano.

### Autoridad, transporte y límites de evidencia

El recibo de PCM-003 en control `b69aeea5c718135bf2501d9eccd49c624e5f94f3` (blob `440da4caaca3405d44d3edb314ad20d1d1c203dd`) confirma que el Owner encaminó el REPORT real T03 y que PCM-003 recuperó su evidencia directamente. Inspeccioné el ACK T02 original en depósito `62924aed9283d323adf3139bbf0a4da44dd4c75c`, blob `f4344613471e4a5c17567bceee56202ae68c47ad`, y verifiqué los blobs, longitudes y hashes de RETURN y MANIFEST ligados al T03. El recibo constituye evidencia positiva de transporte humano sin archivos descargados o recargados por el Owner. La copia JSON íntegra de T03 no estuvo disponible en las fuentes accesibles. La reejecución sobre su JSON original queda **NO EJECUTADA**. El caso sintético que replica el enlace entre instancias conserva esa etiqueta. Para cerrar la evidencia de transporte durable, recuperar el original si existe o registrar un nuevo ensayo con sobre íntegro y recepción durable. Mantener el registro de T03 con su limitación histórica.

El checker entrega `STRUCTURE_VALID_ONLY`. En las pruebas rechazó ausencia de reply en REPORT, autoridad vacía y JSON de clave duplicada. Los casos con autoridad desconocida, correlación errónea, destino equivocado, omisión de evidencia exigida, ruta ausente, SHA incorrecto o ref mutable pasaron forma cuando estaban bien tipados y se detuvieron en la revisión semántica independiente. El control del fixture verifica elecciones, Git y referencias sintéticas mediante reglas explícitas de prueba. Autenticación física, proveedor de routing automático, concurrencia del conector, pruebas interplataforma, consentimiento de un adoptante real y producto externo figuran **NO EJECUTADOS**. La suite ENF histórica no acredita despliegue; IMP-01–05/07 completos y R8 N01/N02 siguen diferidos.

### Inventario incremental e integración

El formato observado cumple el perfil de empaque de R5 con el inventario cerrado del incremento. Incluye los 14 documentos de R5 §9 y `transfer/validate_transfer.py`, más `MANIFEST.sha256`. El checker es opcional, con biblioteca estándar, y el delta está declarado en CHANGELOG y PACKAGE_METADATA. Un consumidor que fijó 14 entradas debe usar el nuevo inventario explícito o conservar su pin. Corresponde al Owner aceptar 15 entradas y la compatibilidad manual al aprobar un candidato exacto. v1.0 y R5 permanecen congelados bajo sus blobs `1ac3689c1e811d1594291afee6b2c1c6efd093d0` y `34b52c0ce02850c6de7ee16a0fee38cb80020304`.

Para preparar una release estable, conservar como perímetro el payload de `bootstrap/successor/`, el builder `tools/build_portable.py`, las pruebas `tests/test_build_portable.py` y `tests/test_transfer_contract.py`, y ZIP más sidecar bajo `bootstrap/dist/successor/`. Conservar los pins históricos por referencia trazable. Aplicar las dos correcciones, fijar versión y marcador de distribución mediante decisión Owner, y producir un nuevo S/D con manifiestos y re-QA del candidato exacto. La comparación de main con D contiene 54 rutas, entre ellas planificación, flujo de CI experimental, ENF histórico y evidencias internas. El perímetro propuesto evita incorporarlas al producto estable.

GitHub mostró `R-MAIN` activa, PR, una aprobación, historia lineal y métodos squash/rebase. La aprobación GitHub de una persona independiente elegible sigue pendiente de acreditación, conforme al antecedente P5. La QA de producto y la elegibilidad para aprobar PR son verificaciones distintas. El futuro plan debe fijar los bytes/árbol esperados, el método admitido, el objetivo exacto, la regla de revalidación y la identidad resultante, que puede diferir de la del candidato revisado. Aplican la autorización separada y el readback de integración.

**Siguiente acción de PCM-003.** Registrar REVISE para D. Encargar PQA-01 y PQA-02 en un sucesor aditivo, recuperar o recapturar evidencia de sobre íntegro, y pedir re-QA focalizada sobre nuevo S/D. Reservar al Owner la decisión posterior sobre candidato, inventario/versionado y ruta de integración tras confirmar el revisor GitHub.

### Fuentes operativas

- [Encargo y alcance fijados](https://github.com/KhaosMagnus/Project-Control/blob/b69aeea5c718135bf2501d9eccd49c624e5f94f3/handoffs/PCM-DEV-002-IQA-001_PCM-PQA-001_BOOTSTRAP_MVP_2026-12-05.md)
- [Recibo del T03](https://github.com/KhaosMagnus/Project-Control/blob/b69aeea5c718135bf2501d9eccd49c624e5f94f3/operations/PCM-DEV-002_RETURN_RECEIPT_2026-12-05.md)
- [Protocolo candidato](https://github.com/KhaosMagnus/Project-Control/blob/e056e2dc33435eb14981f57c0d19faeae01de85d/bootstrap/successor/protocol/GENERIC_PROJECT_CONTROL_PROTOCOL.md) · [Contrato de transferencia](https://github.com/KhaosMagnus/Project-Control/blob/e056e2dc33435eb14981f57c0d19faeae01de85d/bootstrap/successor/templates/TRANSFER_ENVELOPE.md)
- [Regla R-MAIN](https://github.com/KhaosMagnus/Project-Control/rules/27709862) · [Antecedente P5](https://github.com/KhaosMagnus/Project-Control/blob/b69aeea5c718135bf2501d9eccd49c624e5f94f3/records/g2b/PCM-001_G2-B_P5_SECOND_INSTANCE_REVIEW_DISPOSITION_2026-11-20.md)
