# Project Control Master — Dictamen independiente focalizado de vNEXT R4

**Encargo** `PCM-P1-VNEXT-DES-004-IQA-004`  
**Fecha** 2 de diciembre de 2026  
**Candidato** `PCM-P1-VNEXT-DES-004 / R4`, 76,954 bytes, SHA-256 `9afa9f9f07706b5efaf47020e20d9af5039aef759c3a46cd66265dd28b606eaa`  
**Despacho** Mensaje directo y verificable del Owner en esta conversación posterior al paquete preparado, `GRANTED` para `STRICT READ-ONLY / FOCUSED INDEPENDENT DOCUMENTARY RE-QA / REPORT ONLY`.  
**Evaluador y retorno** Instancia ChatGPT revisora de este encargo, con continuidad de la función que emitió IQA-003 y sin participación en la redacción de R4. El acceso comprobado comprende el paquete exacto y las copias de los blobs públicos fijados. La independencia humana, la elegibilidad de PR y el acceso a conversaciones privadas históricas no están acreditados. Retorno a PCM-002 / Project Control Master.

## 1. Dictamen

**DESIGN REVISE.** R4 cierra documentalmente **H02** y **H03** y conserva los cinco cierres anteriores. **M03 queda `PARTIAL`.** R4 exige una QA sobre el commit exacto antes de aceptar un candidato nuevo, distingue ese caso del commit de integración y exige comprobar los bytes del informe. La fila G-E3 sigue admitiendo que una función designada para **verificar** emita también la disposición de **cierre** sin acreditar esa segunda competencia. `VN-IN-02` sitúa el cierre en Control. Un publicador con grant de índice puede recibir un acto formalmente íntegro pero emitido fuera de la delegación de su autor.

El defecto se reproduce por lectura con identidades, hashes, reglas de revalidación y guarda correctos. Se corrige delimitando en G-E3 el acto de Control o su equivalente expresamente facultado para cerrar. Las pruebas técnicas y decisiones reservadas siguen en sus gates.

## 2. Custodia y contratos

### 2.1 Paquete y objetos exactos

Se abrieron los archivos completos del paquete, se comprobaron CRC de transferencia y SHA-256 de sus miembros y se cotejaron los cuatro archivos cubiertos por el manifiesto. Q3 y R3 coinciden byte por byte con las copias examinadas en la revisión anterior. Los tres objetos de evaluación coinciden con los hashes del encargo. El turno directo del Owner acredita el despacho. La ficha preparada y el manifiesto identifican la transferencia.

| Clave | Archivo | Bytes | SHA-256 calculado |
|---|---|---:|---|
| R4 | `PCM-P1-VNEXT-DES-004_R4_FOCUSED_CORRECTIVE_SPEC_DRAFT_2026-12-02.md` | 76,954 | `9afa9f9f07706b5efaf47020e20d9af5039aef759c3a46cd66265dd28b606eaa` |
| R3 | `PCM-P1-VNEXT-DES-003_R3_CORRECTIVE_CONSOLIDATED_SPEC_DRAFT_2026-12-02.md` | 68,833 | `db3aeff89a3ceb6ba1c3f62e0c31f403207754532219ae51c94b452977ee4df7` |
| Q3 | `PCM-P1-VNEXT-DES-003_IQA-003_INDEPENDENT_REPORT.md` | 45,172 | `6bd2742355bc77801e3319aa81a7b1bf015f49512e0e3f244fb6288dd845d3be` |
| D | `PCM-P1-VNEXT-DES-004_IQA-004_PREPARED_READ_ONLY_ASSIGNMENT.md` | 9,053 | `4b8df1ace602a9c37eac0e3880f9f5fe1c3df40330490128dadf42187c87a5aa` |
| M | `PCM-P1-VNEXT-DES-004_IQA-004_TRANSFER_MANIFEST.sha256` | 518 | `fd1c2f135b77232658cce606a62b7369b7d41a7db5b6dcb033ab38565d0ebdd1` |
| ZIP | `PCM-P1-VNEXT-DES-004_IQA-004_PREPARED_TRANSFER.zip` | 75,863 | `7b7120915254a86400f1161e0a92faeb90b3829b3563defa96ccbf6b5f6d3490` |

### 2.2 Fuentes públicas de contraste

Se volvieron a leer las copias de los bytes obtenidos en IQA-003 por las rutas públicas y commits exactos de la tabla. Se recalculó el Git blob SHA-1 de cada copia y se comprobó la coincidencia con D para las cinco fuentes exigidas. Esta IQA reutilizó esas copias de objetos inmutables. Los HEAD vigentes y las capacidades técnicas del repositorio están fuera de esta observación. `DEV` es `e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6` y `META` es `c5f23b9b1533e616a1593d2b74ae35beb696f026` del repositorio público `KhaosMagnus/Project-Control`.

| Clave | Pin | Git blob verificado | Alcance de autoridad y localizador |
|---|---|---|---|
| S1 | DEV | `1ac3689c1e811d1594291afee6b2c1c6efd093d0` | Protocolo portable v1.0 congelado para adoptantes de ese pin. [Fuente fijada](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/protocol/GENERIC_PROJECT_CONTROL_PROTOCOL-v1.0.md) |
| AD | DEV | `e2e563106a29ff3ae63a71009ad20035de906b09` | Defaults GitHub del protocolo v1.0. [Fuente fijada](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/adapters/GITHUB_DEFAULT.md) |
| S2 | META | `3e817012a1207eec3fe20a058333724b13b20506` | Candidato local de autorizaciones. Fuente de criterios de regresión, con estado de publicación documentado en L. [Fuente fijada](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/planning/PCM-GOV-AUTHREQ-DES-002_R2_AUTHORIZATION_GATE_CORRECTIVE_CANDIDATE_2026-11-22.md) |
| S3 | META | `9ed659715a47a199df4b21005382c68678958dc8` | Contrato de procedencia, distinto de vNEXT R3. Política local y prospectiva según S3a. [Fuente fijada](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/records/provenance/PCM-GOV-PROV-DES-003_ATTRIBUTION_CONTRACT_R3_CORRECTIVE_DRAFT_2026-11-20.md) |
| S4 | META | `3b83f096e4d5f2f534db116239fae6bdc76902b2` | Guía de recuperación documental en su ámbito local. [Fuente fijada](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/planning/PCM-GOV-RECOVERY-SOURCE-001_PROJECT_LIBRARY_DISCOVERY_CONTROL_2026-11-22.md) |
| S3a | META | `107aab1f7332849385737655bb171da1b712980a` | Constancia de aceptación local de S3. Primaria para su texto y secundaria para el acto del Owner desde esta instancia. [Fuente fijada](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/records/provenance/PCM-GOV-PROV-R3-ACCEPTANCE-001_LOCAL_OWNER_DECISION_RECORD_2026-11-21.md) |
| S5 | META | `c03dee5fad56a09113741b0cda33065fff374221` | Propuesta SemVer, pendiente de adopción. [Fuente fijada](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/proposals/PCM-VERSIONING-001_SEMVER_POLICY_PROPOSAL_2026-11-22.md) |
| L | META | `aea59a8d203107d107a83a0d4b45691f94dcd086` | Ledger histórico de la publicación documental de S2. [Fuente fijada, líneas 94–100](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/REQUEST_LEDGER.md#L94-L100) |

Los números de línea remiten a los objetos exactos de estas tablas. La comprobación fue documental. Se usaron lectura, hashes, comparación de textos e inventario de IDs. No se ejecutaron builders ni pruebas de producto y no se efectuaron acciones en GitHub, adopciones, integraciones, cambios de roles o releases.

**Límite histórico.** R4:35,43,178,272 relata informes históricos favorables sobre el R2 de autorizaciones. Conservé `SECONDARY_ATTRIBUTED` para esa narración. El ledger al pin acredita la publicación de S2 y el estado consignado entonces. Esta IQA no recibió los originales, el encargo y el acto agregador de esa re-QA. No hay verificación externa del PASS, de un desfase en el ledger ni de hechos originales ya limitados en Q3. Estos predicados son distintos de la verificación de los textos fuente y de R4.

## 3. Delta R3 → R4

| Superficie | Cambio comprobado | Consecuencia examinada |
|---|---|---|
| Autorización y recuperación | R3:143–161 → R4:143–174. Define `affected_write_set`, canal CE-A con grant/guard disjuntos y retorno CE-B sin publicación. Aclara cuándo se obtiene la disposición y cuándo se revalida la continuación. | Rompe la circularidad identificada en Q3 §4.1 y preserva STOP sobre la propia operación y sus efectos. |
| Reconciliación y QA | R3:223–257 → R4:236–272. Añade autoridad agregadora y acto exacto de conjunto, secuencia multi-acto, condición abierta y publicación separada. | Atiende el caso 3/3 sin acto de Q3 §4.2 y conserva la disposición de REVISE no acreditado. |
| Identidad e integración | R3:385–403 → R4:400–418. Nueva decisión QA para Y exacto, tratamiento separado de C, informe congelado verificable, cierre y escritura de índice. | Atiende la identidad y el informe de Q3 §4.3. La competencia para cerrar sigue ambigua en G-E3. |
| Escenarios e inventario | Cambiaron solo cinco filas VN: `VN-RC-01`, `VN-RC-02`, `VN-RC-05`, `VN-IN-02` y `VN-X-03`. §§4–6 y §§8–9 conservan texto respecto de R3, con desplazamiento de líneas. Se actualizan cabecera y remediación. | Amplié el contraste a `VN-RC-05` y a las regresiones transversales indicadas en §6. El resto de IDs permanece idéntico. |

## 4. Disposiciones de los tres hallazgos

| ID | Disposición | Motivación y fuente |
|---|---|---|
| H02 · HIGH | **CLOSED DESIGN** | R4:148,154–174 separa toda mutación de la operación afectada de la custodia documental disjunta. CE-A exige grant vigente y guarda propios, clasificación, actor, efecto aislado y readback. CE-B hace retornar evidencia preparada al custodio y conserva STOP. R4:155–159,170 conserva el examen de autoridad restante, revalidación y no duplicación. Q3 §4.1, S2:88–119, S1:185–210 y AD:11–18. |
| H03 · HIGH | **CLOSED DESIGN** | R4:238–272 confiere la suficiencia del conjunto a una única autoridad o secuencia congelada con acto final. La ausencia del acto mantiene el gate pendiente y la política del gate rige las condiciones abiertas. Dictamen individual, disposición de gate, escritura del ledger y aceptación de producto tienen actos propios. Q3 §4.2, S1:74–97,135–143,214–220. |
| M03 · MEDIUM | **PARTIAL** | R4:354,407–411,416 resuelve H→Y aun con árbol idéntico y R4:369,412,416 distingue C y exige informe verificable. Sin embargo, la misma frase de R4:412 permite que quien fue designado para verificar emita disposición de cierre. La fila R4:369 conserva la comprobación por Control. La integridad del informe y el grant de índice no resuelven quién tiene autoridad para disponer el cierre. Q3 §4.3, S1:69–70,76–91,214–228 y AD:22–28. |

### M03 · Contraejemplo decisivo y condición de cierre

Un integrador autorizado obtiene C por squash conforme al método y publica un informe congelado con los hashes y las evidencias correctos. La autoridad del proyecto designó a V para cotejar bytes, B/H/C, linaje y readback. Conservó en Control el cierre del expediente. V verifica correctamente. Su designación de readback no contiene un acto que le delegue el cierre. Un publicador P tiene grant vigente de índice.

La lectura literal de G-E3 en R4:412 permite que V emita una disposición de cierre y P la publique, porque «Control (o función verificadora expresamente designada para la verificación…)» es sujeto de los verbos que incluyen emitir la disposición. S1:69–70,81,91,226 y la secuencia de `VN-IN-02` en R4:369 exigen que la comprobación de cierre corresponda a Control o a quien tenga esa competencia registrada. El control de precedencia R4:45,76 ayuda a detectar el conflicto. G-E3 y su caso de aceptación deben dar la misma salida sin depender de que el lector corrija la fila.

**Salida requerida para ese caso:** aceptar la verificación de V como evidencia, mantener `INTEGRATION_CLOSURE_PENDING / STOP` para la actualización de cierre y remitir el expediente a Control. Autorizar un equivalente es posible si el contrato o una delegación competente le asigna expresamente **verificar el cierre y emitir su disposición**. Con acto de cierre sobre el informe y C exactos, P actualiza únicamente bajo su grant y demuestra HEAD, bytes y estado del índice por readback. Si falta el grant de P, conservar el acto de cierre y el índice pendiente, sin declarar el gate G-E3 completado. El mismo límite aplica a cualquier transición posterior que dependa del cierre registrado.

**Corrección verificable:** G-E3 debe distinguir tres funciones y sus actos: verificación de evidencia, decisión de cierre por Control o delegado competente y publicación guardada del resultado. La decisión de cierre debe referir la identidad/hash verificados del informe, C y sus precondiciones. Una persona puede cubrir varias funciones cuando su política lo permite y cada competencia está acreditada. Añadir a `VN-IN-02` un caso con verificador designado para evidencia únicamente y otro con delegación explícita de cierre, manteniendo separado el grant de índice.

### Precisiones documentales de menor impacto

- **H03, diagnóstico de 3/3.** R4:259 asocia la falta de acto final con `UNRESOLVED_AUTHORITY`, mientras R4:251,269 lo liga a competencia o designación no acreditadas. Cuando la autoridad está identificada y todavía no ha decidido, el resultado seguro es `QA_GATE_PENDING`. Reservar el indicador adicional para competencia no acreditada hace coherente el enrutamiento. Las dos redacciones impiden `QA_GATE_SATISFIED` mientras falte el acto, por lo que no se reabre H03.
- **H03/M01, grado del antecedente.** Conviene que R4:35 y 43 atribuyan directamente a coordinación tanto la localización como los resultados narrados. La regla operativa R4:272 ya exige aplicabilidad, umbral y acto competente. Esta IQA no usó la tabla abreviada para probar resultados históricos.
- **H02, código de retorno.** R4:168,380 fija `EVIDENCE_PREPARED_NOT_PUBLISHED`; el ejemplo R4:172 abrevia el código. Usar el literal completo en el ejemplo elimina una divergencia nominal sin cambiar el comportamiento.

## 5. Escenarios adversariales y resultados

`DESIGN COVERED` indica que R4 determina la salida documental para las condiciones descritas. `PARTIAL` indica una parte material que queda indeterminada. `FAILED` se reserva para una salida requerida incompatible con el contrato. Ningún resultado de la tabla afirma ejecución.

| Escenario | Disposición | Resultado y evidencia |
|---|---|---|
| H02 / CE-A, producto parcial y control verdaderamente disjunto | DESIGN COVERED | A confirmado aplicado, B pendiente. El custodio con `CONTROL_RECORD_WRITE` vigente y exacto publica evidencia de lectura con guard de control y readback. Cuando el Owner o delegado emite la disposición aplicable, publica ese acto bajo autoridad documental exacta. Conservar intentos, identificación del registro, bytes y alcance. Ninguna escritura de A/B ni consumo, activación o traslado del grant productivo. R4:148,154–174,380. S1:199–210, AD:13–18, S2:113–119. |
| H02 / CE-B, otra ref con efectos acoplados | DESIGN COVERED | Una ref diferente en el mismo repositorio dispara un proceso que modifica el objeto afectado. Falta aislamiento semántico/técnico. CE-A bloqueada. Retornar `EVIDENCE_PREPARED_NOT_PUBLISHED` al custodio competente, con fuente y clasificación. No declarar custodia durable ni reanudar. R4:163–170,228–230,380. S1:199–210 y S4:26–30. |
| H02 / CE-B, grant vencido, general o guard ausente | DESIGN COVERED | Aunque la superficie sea distinta y accesible, un permiso expirado o genérico, o la ausencia de guard verificado, impide CE-A. Conservar retorno preparado y STOP de producto. Si el contrato exige publicación durable previa, el requisito sigue abierto hasta publicación autorizada y comprobada. R4:149,157,167–170. S1:69,201–210 y AD:13–18. |
| H02 / Owner sin decidir o grant histórico sin conciliar | DESIGN COVERED | Con CE-A válida se puede registrar evidencia. Hasta el acto de recuperación del Owner o delegado competente, la disposición preparada no se registra como emitida y A/B siguen bloqueados. Un grant histórico sin conciliar no se utiliza para completar B. R4:148,154–172,380. S2:37,112–119. |
| H02 / acto emitido pero cambian HEAD, actor o condiciones | DESIGN COVERED | Mantener STOP, preservar parent/base y determinar alcance/autoridad restante. Acto de recuperación por sí solo no cubre efecto cambiado. Solo la continuación expresamente autorizada para condiciones actuales puede pasar el preflight, con guard real. Un subefecto completamente aplicado nunca se repite. R4:147–159,170,379–380. S1:201–210, AD:13–18. |
| H03 / dos de tres y luego tres de tres sin acto final | DESIGN COVERED | Ambos casos preservan `QA_GATE_PENDING`. Un informe individual que se declara suficiente para la colección no muta el gate. Si no existe designación válida, añadir `UNRESOLVED_AUTHORITY`. De faltar recepción acreditada, tampoco declarar desactualización del campo de entrega. R4:238–270,353. S1:74–97,218. |
| H03 / secuencia de dos actos y condición abierta | DESIGN COVERED | Si la política fija dos firmas ordenadas y la segunda es constitutiva, la primera deja el gate pendiente. Al completar la secuencia, el acto agregador identifica gate, revisión de candidato/contrato, informes con hashes, independencia, condiciones y corte. Una condición abierta mantiene `QA_GATE_PENDING_CONDITIONS` o permite `QA_GATE_CONDITIONAL` únicamente dentro de la política. El grant de índice y la aceptación de producto mantienen efectos propios. R4:240,259–262,269–270. S1:86–97,218. |
| M03 / Y antes de aceptar, árbol igual a H | DESIGN COVERED | Y exige nuevo dictamen QA sobre su SHA. El contrato fija el alcance de la repetición y vincula el último conjunto requerido de validaciones al candidato aceptado. Una publicación documental que deja H intacto no produce Y. R4:354,407–409,416. S1:135–145,218. |
| M03 / C difiere de H después de squash o rebase autorizados | DESIGN COVERED | E2a autoriza B/H/target/método/delta y política aplicable. E2b revalida autoridad, source, target, QA y guard. C conserva su identidad y requiere linaje, árbol/delta, refs y revalidación aplicable. En presencia de un delta no cubierto o una revalidación obligatoria faltante, conservar evidencia y detener cierre. Escalar a disposición competente y QA exacta aplicable a ese nuevo delta. R4:156–159,369,410–412,416. S1:220–228 y AD:22–28. |
| M03 / informe homónimo, hash erróneo o bytes inaccesibles | DESIGN COVERED | El localizador y la revisión esperados más hash de bytes reales son requisitos. Nombre, digest meramente declarado o coincidencia con otro registro no bastan. `INTEGRATION_CLOSURE_PENDING / STOP`, sin cerrar en el índice. R4:224–226,369,412,416. S1:135–141,226. |
| M03 / verificador sin designación | DESIGN COVERED | Con informe intacto y evidencia técnica completa, una verificación de un tercero sin designación no habilita cierre. Mantener `INTEGRATION_CLOSURE_PENDING / STOP` y volver a Control. R4:45,63,369,412,416. S1:69–70,81,91,226. |
| M03 / verificador designado solo para evidencia | PARTIAL | El verificador puede aportar su readback acreditado. El texto de G-E3 también parece facultarlo a emitir la disposición. Aplicar STOP a cierre e índice hasta el acto de Control o delegado de cierre. §4 y R4:369,412. S1:69–70,81,91,226. |
| M03 / acto de cierre válido y falta grant de índice | DESIGN COVERED | Conservar el acto y el informe, mantener la publicación de estado pendiente y no avanzar el índice. El readback del producto no es readback de la publicación de control. R4:159,369,412,416. S1:199–210,226 y AD:13–18. |

## 6. Cobertura focal y cinco cierres previos

### 6.1 VN y controles de autorización exigidos

| ID | Disposición | Contraste |
|---|---|---|
| VN-X-03 | DESIGN COVERED | R4:148,154–174,380. La misma operación queda en STOP en CE-A y CE-B. El canal disjunto permite un registro propio bajo grant. S2:112–119, S1:199–210. |
| VN-RC-01 | DESIGN COVERED | R4:238–270,353. 2/3 o 3/3 sin acto → gate pendiente. El campo de entrega puede tener un delta distinto si existe fuente competente. S1:95–97,218. |
| VN-RC-02 | DESIGN COVERED | R4:354,407–409,416. H→Y antes de aceptación impide traslado de QA aun con árbol igual. S1:135–145,218. |
| VN-RC-04 | DESIGN COVERED | R4:247–255,267,356. REVISE del mismo pin sin designación acreditada → localizado, autoridad no resuelta, evidencia faltante si aplica y STOP dependiente. S1:65–72,218. |
| VN-RC-05 | DESIGN COVERED | R4:242–253,259–262,357. Sin discrepancia probada, mantener el campo correcto, incluido un estado pendiente sin acto requerido. S1:95–111. |
| VN-IN-02 | PARTIAL | R4:369,410–412,416 confirma B/H/C, método, guarda y evidencia de informe. La designación solo para verificación no resuelve la competencia de cierre en la tabla de gates. S1:220–228 y AD:22–28. |
| VN-AR-08 | DESIGN COVERED | R4:143–145,174,342. Error con efecto desconocido e inconcluso → STOP operativo, IDs y readbacks preservados. La regla CE-A de PARTIAL no concede escrituras bajo UNKNOWN. S2:112–119. |
| VN-AR-09 | DESIGN COVERED | R4:133,146,157–159,343. Readback completo del efecto exacto implica no repetición y consumo one-shot correspondiente. S2:113–114. |
| VN-X-02 | DESIGN COVERED | R4:91,147,157–159,379. Ausencia de efecto comprobada más HEAD cambiado → detener el intento obsoleto. Un nuevo intento bajo el mismo ID exige condiciones cubiertas y guarda real. S2:115,119, S1:199–210 y AD:13–18. |
| VN-X-05 | DESIGN COVERED | R4:238–272,382. Un reporte sobre Y está fuera del gate X. Localización de uno sobre X no demuestra suficiencia colectiva, recepción o aceptación. S1:135–143,218, L:94–100. |
| AR-AC07 | DESIGN COVERED | S2:88–119,162 → R4:143–174. La salida PARTIAL conserva efecto, consumo, autoridad y una ruta documental con permiso independiente. |
| AR-AC09 | DESIGN COVERED | S2:118,147,164 → R4:73,92,150,174,207–212. Relevo conserva grant, intentos, evidencia, contrato y precondiciones. El custodio receptor acredita acceso y sus propios permisos. |
| AR-AC10 | DESIGN COVERED | S2:119,165 → R4:90,133,157–159. Para publicación ordinaria se preservan intake, expected-head, parent/linaje, árbol, paths/blobs y refs. El caso específico de la autoridad de cierre de integración sigue en M03. |

### 6.2 Regresión de los cinco cierres

| Hallazgo previo | Disposición | Casos y evidencia |
|---|---|---|
| H01 | **CLOSED DESIGN conservado** | `VN-AR-02/06/10`, `VN-X-01`, `AR-AC03/05`: botón sin envío sigue preparado, con entrega queda pendiente, B′ de diseño mantiene ejecución falsa y B′ operativa requiere un acto de alcance exacto. Una directiva suficiente no necesita Request ficticia. Aceptación reportada según su fuente y adopción por separado. R4:54–57,70–75,122–137,336,340,344,378. S2:39,69–84,158,160 y S3:117–127. |
| H04 | **CLOSED DESIGN conservado** | `VN-BD-01` **DESIGN COVERED**: byte alterado en export falla cotejo por ruta/blob antes del ZIP. `VN-BD-02..06` y `VN-X-06`: extras bajo raíz bloquean, herramientas fuera se excluyen, alias y symlinks bloquean, v1.0 preservada y hashes internos y externos mantienen bases distintas. R4:278–300,306–327,362–367,383. S1:99–111,131–145,253–257 y Q3 §§2.2,5. |
| H05 | **CLOSED DESIGN conservado** | `VN-VR-01` **DESIGN COVERED**: un requisito obligatorio que vuelve inadmisible un flujo válido es una ruptura, aun con migrador. MAJOR sigue condicionado a que se adopte SemVer. `VN-VR-04` y `VN-X-04`: preservan adopción por acto exacto y migración de one-shot `UNKNOWN` con ID, intentos y STOP. R4:198–219,358,361,381,387–398. S1:185–197,243–257 y S5:7–16. |
| M01 | **CLOSED DESIGN conservado** | `VN-PV-01..04` y familia A1–A12: §4 se mantiene y los nuevos actos (disposición, agregación, verificación) preservan la procedencia por actor y fuente. Una cuenta no demuestra independencia de otra persona. El límite histórico de A5–A8 permanece según Q3 §6.4. R4:60–64,184–194,345–348. S3:20–54,117–179 y S3a:20–42. |
| M02 | **CLOSED DESIGN conservado** | `VN-SR-03` **DESIGN COVERED**: informe privado que CE-A quisiera registrar en un repositorio público exige clasificación y acto que cubra los bytes y destino. Si es sanitizable, copia revisada con autorización. CE-B tampoco es permiso de transferencia al custodio por cualquier canal. `VN-SR-01/02/04`, `VN-X-07` y SR-T preservan búsqueda previa, hash de copia vs. original y alcance de custodia. R4:167–168,223–232,349–352,384. S4:21–32,52–65. |

**Inventario directo.** R4 tiene 36 filas VN base y 8 transversales. El conjunto de IDs coincide con R3, sin duplicados, faltantes ni adiciones. Se enumeraron los controles heredados de sus tablas fuente y se contrastaron con Q3: 14 AR-AC + 18 AR-T + 6 AR-N en S2:152–203, 12 A1–A12 en S3:162–177 y 8 SR-T en S4:54–65. Son 58 IDs únicos. R4 los conserva por referencia a las fuentes. El alcance focal permitió resolver la regresión por diff y casos afectados, con la excepción material de M03 localizada en G-E3 y VN-IN-02. Esa brecha no exige repetir filas ajenas al cierre de integración.

## 7. Riesgo residual y retorno a PCM-002

El riesgo abierto es un cierre asentado por una cadena que verifica correctamente la evidencia, pero carece de un acto de cierre emitido por la función competente. La aceptación de producto, el resultado de integración verificado y el cierre registrado deben seguir reportándose por sus fuentes respectivas.

La viabilidad de CE-A depende del aislamiento y la guarda efectivos del canal que adopte cada proyecto. La futura QA de producto deberá comprobarlos, además del comportamiento concurrente, guard real, builds, migración y resultados de integración. La política podrá definir agregación de varios dictámenes y condiciones en su contrato congelado. Las decisiones de adopción, compatibilidad, versión, elegibilidad, publicación y release siguen en sus expedientes. El límite de la re-QA histórica de S2 permanece como se indicó en §2.2.

**Retorno:** conservar R4, R3 y Q3 por identidad. Enviar a PCM-002 el único hallazgo material pendiente. Corregir G-E3 y su caso VN-IN-02 para exigir competencia expresa de cierre y mantener el índice pendiente si falta el acto o el grant de publicación. Una revisión documental sucesora focalizada puede verificar esa corrección con los contraejemplos de §4 y §5.

```text
H02: CLOSED DESIGN
H03: CLOSED DESIGN
M03: PARTIAL
PREVIOUSLY_CLOSED_REGRESSIONS: H01/H04/H05/M01/M02 CLOSED DESIGN CONSERVED
VN_IDS_PRESENT: 44
VN_DUPLICATE_IDS: NONE
LEGACY_IDS_EXPECTED: 58
DESIGN_QA_VERDICT: DESIGN REVISE
```
