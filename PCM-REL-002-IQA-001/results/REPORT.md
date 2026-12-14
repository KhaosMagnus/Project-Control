# PCM-REL-002-IQA-001 · QA independiente de perímetro y rutas de entrada

**Dictamen general: REVISE para el sucesor exacto `32b3ea0d2752c34b06df84f384b7028d0294b2e6`.** Perímetro modular, transporte por archivos, invariantes previas y regresiones superan la prueba. Dos hallazgos de adecuación al uso requieren corrección antes de la aceptación: retornos sin cambio de adopción y una enumeración incompleta en la revisión manual de sobres.

| Objeto | Pin exacto |
| --- | --- |
| Candidato | `32b3ea0d2752c34b06df84f384b7028d0294b2e6`, árbol `71e68141eee1077514a43fd9ab9ee231dce59cb3`, único padre RD `50d388d978cdf281154afe46add597196e29a1ca` |
| Encargo T01 | Control `ea7f487ada93cdc53f83e960b21e5683934170b6`, blob `4af478ca9fe90ad8a8a473ef50925a0655026e32`, 6.556 bytes, SHA-256 `d8392009cf10c7e05f5b2085c228bd73b3903abe1810a398e583e8f2f9bd6997` |
| Autoridad | AUTHREQ-005 GRANTED en `5e805f4e6a829d7a73d3409a92979cc656d578be`, blob `31940cbd0323cbcbae2a25fd859f3485b80dafac`, AUTHREQ-001/002 para delegación y depósito y AUTHREQ-003 C HOLD para integración, release y permisos |
| Despacho T01 | `b739c87ea0c78e618bcac54f13a5180208a33b45`, blob `416945539e9bb32fdd715a050982d688522ec40a` |
| ACK T02 | `b8a42cd263ee0b805dd192465c518a92a927f3a6`, blob `a5cc44607f6ea0c7d158042aa710b94f6e8793e2`, 1.530 bytes, SHA-256 `e1168502ebc17d148faaff3626457e1648dced6f571cf315e7fb19205c41c6c6` |
| Protocolo | Blob `c798b860205fd777d0b875bb84527e1ac90e0ae9`, SHA-256 `57d6f4c2f3afaac4d40248bebd9218f623244a268a236f8242ee31062ce7cc65` |
| Guía de entrada | Blob `099b92deeb19ed87838e80ef20f08c1fff5362f9` |
| Manifiesto de producto | Blob `655b2ab3ae4f1dc7b78f92837a118a226270f81a`, SHA-256 `4ca78f48e8b5c72f263ac61647690dba3a030e7461b0d64498cfc6595b13dc26` |

PCM-PQA-001 revisó D2 y RD como QA y carece de contribuciones de autoría en el sucesor. La cuenta visible GitHub fue KhaosMagnus (328893145), con identidad física independiente **NOT_VERIFIED**. Leí de GitHub el ACK íntegro y cotejé su manifiesto a las 05:21:01 UTC del 14 de diciembre, 23:21 del día 13 en Ciudad de México, antes de las pruebas materiales.

## Verificación independiente

- **Perímetro y distribución PASS.** Siete rutas de modo 100644 modificadas, un manifiesto añadido, cinco rutas retiradas y nueve blobs intactos para 17 archivos finales, todos regulares. Verifiqué los 15 hashes internos y comparé README y manifiesto con el árbol completo. Coinciden 17/17 bytes de archivo por GitHub directo, tarball de fuente GitHub del commit y carpeta independiente preparada desde los objetos Git. Revisé 41 enlaces relativos y sus fragmentos. Los tres enlaces externos son históricos. Probé rechazo de archivo faltante, extra, rutas duplicadas, inseguras o ambiguas. El manifiesto comprueba consistencia y el pin confiable separado establece procedencia. El build y los archivos de desarrollo quedan fuera.
- **Preparación con los archivos recibidos PASS.** Desde una carpeta sin Git leí los documentos y preparé tres borradores A/B/C con shell de lectura de entorno restringido, sin invocar Python, el builder, el repositorio de origen, URLs históricas ni red. La plataforma rechazó crear un namespace de red. Esta evidencia demuestra la sesión ejecutada sin llamadas de red, con acceso real al destino pendiente para cualquier efecto. Las pruebas independientes de custodia, regresión y Git usaron Python como arnés de QA.
- **Invariantes y transferencia existente PASS.** §§0–15 exactos respecto de RD, incluida la distinción entre ACK/REPORT directos y asignación causal y el requisito de ACK durable de §7. §16 preserva sus obligaciones y añade reglas de entradas, ambigüedad, reuso y equivalencia. §17 cambia enlace y descripción de entrada. Checker, adaptador y siete plantillas son los blobs previos. Ejecuté 19/19 pruebas del blob RD `b413620c10d6c794378a6a738d80ff29f9ef890b` en un arnés externo que apuntó al producto exacto. Verifiqué las 10 entradas de evidencia del autor y su sobre con sidecar separadamente. El checker acredita forma.
- **Rutas y efectos.** Derivé 20 casos sintéticos de la regla escrita. Ejecuté Git local en A, B y C, con creación tras ACK, rechazo real de un commit distinto mediante `git update-ref` con el valor esperado obsoleto, conservación de procesos existentes y de histórico/UNKNOWN y recuperación desde un lector nuevo. El fixture B modeló un retorno diagnóstico separado para no adopción y C conservó el checkpoint existente en recuperación. Son soluciones de prueba que exponen la distinción que falta en el producto. Los 20 casos del arnés son oráculos explícitos de QA, sin automatización de rutas ni prueba de comportamiento general de un agente.

## Hallazgos y cierre

### F01 · MEDIA · El retorno común deja sin definición desenlaces de B y C

START_HERE §2 permite B no adopción y C reconciliación con pin idéntico. En §§6–7 manda rellenar el retorno después de R1 y contempla llamarlo checkpoint de adopción. La plantilla BOOTSTRAP_RETURN solo ofrece COMPLETE o BLOCKED y pide protocolo adoptado y primer checkpoint con adopción aprobada. La guía de migración exige conservar el registro de adopción existente.

**Caso B.** Un proyecto con proceso propio, sin pin y con decisión competente de no adoptar puede cerrar el diagnóstico conservando su proceso. El retorno oficial no indica cómo mantener los campos de adopción como no aplicables ni distinguir ese resultado de un bloqueo. En uso limitado de componentes sin adoptar el protocolo completo tampoco separa el pin de referencia del pin formalmente adoptado. Las salidas plausibles inducen bloqueo artificial o una adopción implícita. **Caso C.** Tras reconciliar o recuperar con pin idéntico, R1 de readback/registro puede ser posterior al checkpoint original. Una aplicación literal de la instrucción general puede clasificar el retorno de recuperación como nueva adopción. La instrucción habla de estado inicial, lo que permite una interpretación correcta, pero la extensión del gate a todos los desenlaces deja ambiguo qué campos conservar.

**Cierre.** Definir en la guía común un retorno terminal de diagnóstico/no adopción, el retorno limitado según alcance y el retorno de recuperación que conserva el checkpoint original. Identificar campos aplicables, valores N/A justificados, autoridad y destino ya autorizado cuando no se escribe gobierno receptor. Mantener el gate de publicación para efectos autorizados. Probar B nula con proceso intacto, B limitada sin pin completo y C mismo pin con checkpoint original y HEAD observado distintos. Si se requiere tocar una plantilla fuera del perímetro aprobado, someter ese delta al Owner antes de implementarlo.

### F02 · MEDIA · La revisión manual no fija todos los valores de clasificación

START_HERE §§5, líneas 62–68, encarga cotejar una clasificación permitida. La plantilla muestra el literal PUBLIC_CLEARED y describe la custodia privada de material restringido. El protocolo §7 también exige custodia autorizada, pero los documentos enlazados no enumeran el literal RESTRICTED como valor del campo. El checker, línea 45, admite exactamente PUBLIC_CLEARED y RESTRICTED. Un operador puede conseguir el literal leyendo el código incluido, aunque el camino documental no le indica esa fuente y debe ser equivalente cuando el checker no está disponible. Quedan verificados tipos, identificadores, duplicados, digests, límites y frontera semántica. La brecha afecta la revisión manual de un sobre restringido.

**Cierre.** Documentar ambos valores exactos con el camino manual. Verificar que RESTRICTED pasa forma y requiere ruta privada, y que restricted e INTERNAL se rechazan por forma. Mantener STRUCTURE_VALID_ONLY y las comprobaciones separadas de autoridad e integridad.

## Resultado por criterio, límites y ruta al Owner

CRITERIA.md contiene los ocho D y un contraste AC01–AC12 derivado de los requisitos fijados. Los contratos citados describen los requisitos sin numerar una matriz AC. La correspondencia a una posible numeración canónica externa queda INCONCLUSIVE. Los hallazgos anteriores bastan para REVISE con independencia de esa limitación.

El producto se audita comenzando por README en el sucesor exacto. El protocolo es el contrato normativo. START_HERE y MIGRATION orientan entradas y continuidad; PACKAGE_METADATA y MANIFEST fijan alcance e integridad; VERSIONING_POLICY liga los pines a decisiones externas; el adaptador implementa la ruta Git; las siete plantillas y el checker son apoyos operativos. El estado vigente de aceptación, integración o release puede fijarse mediante un registro externo autorizado con commit, árbol, huellas y precedencia, conservando bytes históricos. El sucesor sigue pendiente de aceptación y de auditoría del Owner. No se probó adopción real, autenticación física, elegibilidad del revisor de PR, concurrencia del conector ni otras plataformas.

**Siguiente paso PCM-003.** Registrar REVISE sobre este pin y acotar la remediación F01/F02. Pedir re-QA de los desenlaces y del contrato manual sobre el nuevo pin. Mantener la auditoría del Owner, la aceptación exacta y las autorizaciones de integración/release como hitos posteriores.

- [Inicio de auditoría del Owner](https://github.com/KhaosMagnus/Project-Control/blob/32b3ea0d2752c34b06df84f384b7028d0294b2e6/README.md)
- [Encargo autorizado](https://github.com/KhaosMagnus/Project-Control/blob/ea7f487ada93cdc53f83e960b21e5683934170b6/handoffs/PCM-REL-002-IQA-001_PCM-PQA-001_PRODUCT_BOUNDARY_ENTRY_ROUTES_QA_2026-12-13.md)
- [ACK durable](https://github.com/KhaosMagnus/Project-Control/blob/b8a42cd263ee0b805dd192465c518a92a927f3a6/PCM-REL-002-IQA-001/ack/ACK_ENVELOPE.json)
