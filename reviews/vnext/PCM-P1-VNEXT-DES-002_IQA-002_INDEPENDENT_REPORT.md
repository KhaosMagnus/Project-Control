# Project Control Master — Dictamen independiente del diseño vNEXT R2

**Encargo** `PCM-P1-VNEXT-DES-002-IQA-002`  
**Candidato** `PCM-P1-VNEXT-DES-002 / R2`  
**Dictamen** `DESIGN REVISE`  
**Corte de los adjuntos** 30 de noviembre de 2026  
**Fecha del informe** 1 de diciembre de 2026, Ciudad de México  
**Destino** PCM-002, por conducto del Owner

## 1. Dictamen

R2 cierra **H05** y **M01** en diseño. Quedan **seis hallazgos materiales parciales**. Los bloqueos principales son la distinción operativa entre una solicitud y una decisión, el cierre y la recuperación de escrituras parciales, los criterios para declarar satisfecho un gate de QA y la identidad de los bytes que entran y salen del constructor. Persisten dos brechas de alcance en recuperación documental e integración. La matriz del autor en R2 §13 se usó como índice de cambios, y cada disposición se obtuvo del contraste del texto operativo, los escenarios y las fuentes fijadas.

La auditoría cubre **8 hallazgos, 44 escenarios VN y 58 controles heredados**. Los resultados califican el diseño documental. Los casos históricos y las capacidades del backend se califican por su propia evidencia. El baseline v1.0 conserva nombre, bytes, pin y alcance en los adoptantes que lo hayan fijado. El sucesor R2 sigue siendo candidato documental pendiente de aceptación, implementación, release y adopción.

**Disposición recomendada a PCM-002.** Preparar un sucesor documental identificado por archivo nuevo y digest. Resolver primero el contrato de autoridad, disposición QA y cierre de escrituras, porque gobierna también adopción, empaquetado y release. Corregir los resultados esperados que hoy admiten estados distintos ante la misma entrada. Someter el sucesor exacto a nueva re-QA antes de solicitar implementación.

## 2. Encargo, independencia y fuentes

### 2.1 Alcance y grado de autoridad

El despacho D:3–8 y D:68–70 delimita una revisión documental de solo lectura y retorno mediado por el Owner. En este hilo se recibió directamente la instrucción de ejecutar IQA-002 con los cuatro adjuntos, dentro de ese alcance. El mensaje histórico «adelante» del 30 de noviembre se conoce por D y se califica `SECONDARY_ATTRIBUTED`. El estado de transporte escrito en D corresponde al momento en que se preparó ese documento. La recepción en este hilo y la entrega del informe son hechos de esta revisión. La recepción y reconciliación por PCM-002 quedan pendientes de evidencia de ese destino.

**Evaluador** ChatGPT en el rol de IQA-002, separado de la función de redacción de PCM-002 para esta evaluación. La cuenta alterna preferida, su identidad comparada con IQA-001 y la separación entre personas no se verificaron. El resultado se limita a re-QA documental y no acredita independencia humana. Las operaciones fueron lectura de adjuntos y consultas públicas de solo lectura, comprobaciones de identidad documental y elaboración de este informe. No hubo cambios en GitHub, ejecución de builders, pruebas técnicas, implementación ni decisiones reservadas al Owner.

### 2.2 Adjuntos exactos

Los tres tamaños y SHA-256 coinciden con los valores exigidos en D:16–18. Se leyeron los tres documentos completos. Los sufijos de copia entre paréntesis que presentan los adjuntos identifican su nombre local. La identidad se verificó sobre los bytes de esas copias. Las referencias `R2:nn`, `C:nn`, `Q:nn` y `D:nn` remiten a líneas físicas de los adjuntos.

| Ref. | Nombre canónico | Bytes | SHA-256 calculado |
|---|---|---:|---|
| D | `PCM-P1-VNEXT-DES-002_IQA-002_OWNER_GRANTED_DISPATCH_2026-11-30.md` | 6,985 | `08cac336582b8b49e7edc6cedac4c1b944d853ed23c212735af26786a4ec1e8e` |
| R2 | `PCM-P1-VNEXT-DES-002_R2_CORRECTIVE_CONSOLIDATED_SPEC_DRAFT_2026-11-30.md` | 53,023 | `b5127353d42d66d983a9e5e3543e26fdedfc31e1484655d0b6cf70c73630db06` |
| C | `PCM-P1-VNEXT-DES-001_CONSOLIDATED_SPEC_DRAFT_2026-11-30.md` | 31,095 | `0a51733beb9d949a893f96266314be9687efd5eb14c220e9d467785e89a6b1fd` |
| Q | `PCM-P1-VNEXT-DES-001_IQA-001_INDEPENDENT_REPORT.md` | 53,514 | `6f321baf08bcaa06be9f09447d819337784cb16ceb058955e347e3b371358353` |

El SHA-256 de D se registra como huella observada de la copia recibida. El encargo no aporta un digest externo para D. La diferencia entre C y R2 y la matriz de IQA-001 se evaluaron con los adjuntos, sin depender del diff o manifiesto opcional del autor.

### 2.3 Contratos públicos comprobados

Se obtuvieron los bytes por ruta y commit y se recalculó el Git blob SHA-1. `DEV` = `e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6`, snapshot de `dev/portable`. `META` = `c5f23b9b1533e616a1593d2b74ae35beb696f026`, snapshot de `meta/project-control`. Los pines sustentan afirmaciones históricas y reglas fijadas. Las refs, permisos y reglas vigentes quedan para el gate que los necesite.

| Ref. | Pin | Git blob SHA-1 comprobado | Fuerza y uso | Fuente |
|---|---|---|---|---|
| S1 | DEV | `1ac3689c1e811d1594291afee6b2c1c6efd093d0` | Protocolo v1.0 congelado. Marco superior para adoptantes cuyo pin sigue en v1.0 | [Protocolo v1.0](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/protocol/GENERIC_PROJECT_CONTROL_PROTOCOL-v1.0.md) |
| AD | DEV | `e2e563106a29ff3ae63a71009ad20035de906b09` | Adaptador histórico GitHub. Implementación recomendada de garantías semánticas | [Adaptador GitHub](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/adapters/GITHUB_DEFAULT.md) |
| S2 | META | `3e817012a1207eec3fe20a058333724b13b20506` | Candidato R2 de **autorizaciones**, contraste de regresión de diseño exigido por D. L registra publicación documental y no adopción al pin | [R2 de autorizaciones](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/planning/PCM-GOV-AUTHREQ-DES-002_R2_AUTHORIZATION_GATE_CORRECTIVE_CANDIDATE_2026-11-22.md) |
| S3 | META | `9ed659715a47a199df4b21005382c68678958dc8` | Contrato de procedencia R3 conservado. Alcance de la aceptación documentada en S3a | [Procedencia R3](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/records/provenance/PCM-GOV-PROV-DES-003_ATTRIBUTION_CONTRACT_R3_CORRECTIVE_DRAFT_2026-11-20.md) |
| S3a | META | `107aab1f7332849385737655bb171da1b712980a` | Constancia local y prospectiva. Primaria para su texto, secundaria para el turno Owner original | [Constancia R3](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/records/provenance/PCM-GOV-PROV-R3-ACCEPTANCE-001_LOCAL_OWNER_DECISION_RECORD_2026-11-21.md) |
| S4 | META | `3b83f096e4d5f2f534db116239fae6bdc76902b2` | Guía documental local. Su texto registra autorización local y deja pendiente adopción portable | [Recuperación documental](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/planning/PCM-GOV-RECOVERY-SOURCE-001_PROJECT_LIBRARY_DISCOVERY_CONTROL_2026-11-22.md) |
| S5 | META | `c03dee5fad56a09113741b0cda33065fff374221` | Propuesta de SemVer, pendiente de adopción | [Propuesta de versionado](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/proposals/PCM-VERSIONING-001_SEMVER_POLICY_PROPOSAL_2026-11-22.md) |
| S6 | DEV | `83a580f9d2339e566ea2a2ceddfa98b39f9ef07f` | Builder histórico leído como texto | [Builder histórico](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/legacy/build_package_yu3doh_v1.py) |
| S6p | META | `14e2afa2ce8e3d7ecf6fcf14dd87870294c2aafa` | Inventario y preflight del maestro. Condiciones locales de distribución y PR | [Preflight](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/planning/PCM-P1-PREP-001_PORTABLE_BOOTSTRAP_EXTRACTION_READINESS_2026-11-22.md) |
| L | META | `aea59a8d203107d107a83a0d4b45691f94dcd086` | Ledger al pin, especialmente su entrada sobre publicación de S2 y siguiente gate | [Ledger, líneas 94–100](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/REQUEST_LEDGER.md#L94-L100) |
| P8 | META | `9e415e8380d245ffe2f12ffba96e0ef661a3e6b1` | Consolidación local de la enmienda y propuesta de decisión, §§2–5 | [Consolidación P8](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/records/g2b/PCM-001_G2-B_P8_UNI_DUAL_FOCUSED_QA_CONSOLIDATION_AND_OWNER_DECISION_2026-11-20.md) |

**B1 — Bootstrap histórico.** El árbol DEV contiene exactamente once blobs regulares bajo la raíz histórica, diez archivos de payload más `MANIFEST.sha256` (blob `0d84759f07155f17f60993ff9950655b4e54fec5`). Se cotejaron los diez Git blob IDs con S6p y los diez SHA-256 de los archivos fuente con el manifiesto. Se leyeron el ZIP histórico (62,955 bytes, blob `13eae102d5aed553d4fb3a023ab77b71601306b2`) y su sidecar (blob `43d6943b5ac7a6df421f08e78bd993ce400164f1`). El SHA-256 calculado del ZIP, `c3c5cb0c896d7e11696948e7677d74ea077a87d27350064b1ad6d521ceb74f6e`, coincide con el sidecar y S6p. El SHA-256 del protocolo embebido coincide con B1 y S6p, `586cb4d8740e33ac8a3a6db65a5ce1506fe855ca1968adacd3034352106c70e3`. El alcance de esta comprobación es identidad y custodia, sin extracción del ZIP, CRC ni reproducción. [Árbol histórico](https://github.com/KhaosMagnus/Project-Control/tree/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap) · [Metadatos B1](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/PACKAGE_METADATA.md) · [Manifiesto B1](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/MANIFEST.sha256)

**Hechos históricos y límites de recuperación.** S2 mide 23,117 bytes y su SHA-256 `fcf3acab3927731b61e6c7ca3a8f4ab4ca9b1b0fe27b19a3be152fd369fdfc15` coincide con L:98. S3 tiene SHA-256 `325bd44c8ab572cd7229219d7f08325e170c0e0797f9025c1abae4abb0a10cad`, coincidente con S3a:14. Los dos informes de re-QA sobre **S2** y el anexo de Grok alegados en R2:35,43,151,234 no se adjuntaron. La lista accesible de fuentes del proyecto estaba vacía y las búsquedas por sus nombres en la biblioteca accesible no devolvieron esos originales. Las afirmaciones sobre disponibilidad local, PASS, conteos y cierre F1–F3 se conservan como afirmaciones del autor, `SECONDARY_ATTRIBUTED / UNVERIFIED` para este evaluador. El ledger observado acredita el siguiente gate registrado al pin, no un desfase probado ni el estado vigente. Los mensajes Owner originales sobre aceptación S3 y actuación histórica de G2-B tampoco se verificaron. Las etiquetas de evidencia primaria local de las constancias no se trasladan a este evaluador.

### 2.4 Criterio aplicado

`CLOSED DESIGN` indica cierre documental del hallazgo en el conjunto de la especificación. `PARTIAL` reconoce remediación real con una brecha material residual. `OPEN` implica ausencia de corrección eficaz, e `INCONCLUSIVE` falta de fuente decisiva. Para casos individuales, `VERIFIED` indica una respuesta exigible por las reglas escritas, `PARTIAL` una salida insuficientemente determinada, `FAILED` una salida equivocada para una entrada admitida o en conflicto con una regla aplicable. Una prueba de diseño puede quedar `VERIFIED` aunque su ejecución futura o los hechos de un ejemplo histórico sean `INCONCLUSIVE`. Cuando un caso recorta un fenómeno, se califica ese estímulo y se remite a la brecha transversal relevante.

La precedencia es por alcance. S1 y el control adoptado gobiernan a sus adoptantes. S2 sirve como referencia de regresión, S3/S3a y S4 conservan su alcance local, y S5 es la propuesta que se contrasta de forma condicional. Q identifica los defectos a reexaminar. Los textos del autor sirven para observar qué afirman y qué exigen, con grados separados para los actos que narran.

## 3. Disposición independiente de los ocho hallazgos

| ID y severidad original | Disposición | Evidencia en R2 y contraste | Límite de cierre |
|---|---|---|---|
| **H01 · HIGH** | **PARTIAL** | R2 §§2.1, 3.1–3.3 separa borrador de emisión, exige solicitud real o bloqueo, permite la vía directa auténtica, fija campos por clase y conserva rechazo terminal. R2:71–72,89,302,340 preserva B′, su fuente y el permiso por cláusula. Q:224–228, S2 §§2–4 y S1 §§3–5. | Falta una transición inequívoca para `ACCEPT_MODIFIED` solo de diseño y su efecto en solicitud y cierre, distinta de `GRANTED_MODIFIED` (R2:56,119–132 frente a S2:76–78 y S3:113). Para directiva sin Request el modelo debe marcar la solicitud como ausente y mantener la decisión efectiva. Además, el botón de VN-AR-02 es compatible tanto con borrador como con solicitud emitida y pendiente (R2:122–123,298). Fijar el antecedente de emisión y el mapeo por cláusula. |
| **H02 · HIGH** | **PARTIAL** | R2:58–62,87–93,134–147 define el vínculo durable, consumo de one-shot, reintento condicionado, no duplicación y guard atómico o `BLOCKED_ADAPTER / NO WRITE`. VN-X-02/08 confirma STOP ante HEAD cambiado o medio incapaz. Q:230–234, S2 §§5.1–5.2, S1 §§8,12–14 y AD:11–18. | R2:143 ante `PARTIAL` manda STOP de «efectos nuevos». R2:342 manda STOP de «nuevas escrituras». Una escritura para completar la misma operación puede presentarse como efecto previo y debe quedar bloqueada hasta reconciliación. Explicitar lecturas permitidas, comparación del delta y comprobación de actor, alcance y condiciones antes de cualquier escritura de continuación. El readback Git de R2:147 enumera antes/después, árbol, blobs y refs, pero no exige explícitamente prueba de parent/linaje del ajuste frente al expected-head y al intake. Conservar esa prueba y los permisos vigentes al relevar. |
| **H03 · HIGH** | **PARTIAL** | R2 §7 incorpora identidad, competencia, tipo de QA, condiciones, hallazgo de informes, alertas y facultad de escritura separada. R2:232–234 mejora C:160,174 y no atribuye aceptación al Owner por un PASS. Q:236–240, S1 §§3,8,14, S2 R2-INV-06 y L:94–100. | El texto distingue aplicabilidad y gate satisfecho (R2:211), pero el ejemplo y VN-RC-01 aún permiten asociar `QA REVIEW COMPLETED`/desfase del **gate** con aplicabilidad (R2:232,315). Especificar agregación del contrato, cantidad/clase de QA, resultado y tratamiento de condiciones. El campo de informes puede quedar desactualizado antes que el gate. VN-RC-04 omite salidas de §7.1 para competencia incierta o evidencia insuficiente. R2:234 debe atribuir el supuesto `REPORTS_LOCATED` a la coordinación que afirma haber observado los originales. |
| **H04 · HIGH** | **PARTIAL** | R2 §§8–9 cierra inventario (14 + manifiesto), excluye tools/tests, prohíbe todo symlink, exige CRC/digests y separa salida de v1.0. Elimina la dependencia histórica de S6:9–18,28–31. Q:242–251, S1 §§6,8,17, S6p:15–47 y B1. | R2:240 explicita cotejo de bytes para checkout limpio, pero permite «snapshot exportado» sin fijar que su resultado sea byte a byte el árbol de insumos aprobado. Una exportación transformada puede lograr dos ZIP idénticos a partir de bytes equivocados. R2:289 también deja indeterminado qué revisión y digest deben figurar dentro de los miembros. Distinguir digest interno del protocolo/insumos y digest externo de manifiesto/ZIP, y prohibir autorreferencias. R2:345 requiere aclarar el tratamiento de extras en tools fuera del inventario. |
| **H05 · HIGH** | **CLOSED DESIGN** | R2 §§5 y 11 registra acto/corte efectivo, equivalencias, pin anterior, abiertos y duplicación prohibida. Conserva ID, intentos, fuente y bloqueo de `UNKNOWN/PARTIAL`, QA ligado al pin y rollback sin reabrir grants consumidos. Q:253–257, S1 §§12,16–17 y S5:7–16. | Se satisface el contrato documental y la no adopción automática. La semántica de MAJOR es condicional a que se adopte SemVer y exista ruptura demostrada. Quedan para decisión y prueba futura la política, etiqueta y compatibilidad de workflows y adaptadores concretos. |
| **M01 · MEDIUM** | **CLOSED DESIGN** | R2 §§2 y 4 separa identidad, afirmación y fuente, autorizador, operador, verificador y QA. B′ conserva autor de la edición y el agente conserva autoría de lo redactado. La corrección exige acto competente, vigencia y sucesión. Q:259–261, S3 §§1–4, S3a §§2–4 y S1 §§4,6. | La competencia se acredita por ámbito. En el gobierno local se preserva la reserva al Owner de S3/S3a, y un delegado solo puede actuar si el control aplicable le atribuye esa decisión. La conclusión de diseño deja abiertos los grados de los hechos de P5→P6. |
| **M02 · MEDIUM** | **PARTIAL** | R2 §6 resuelve homónimos, distingue versiones/pin/HEAD, preserva custodia y exige clasificación, saneamiento y alcance de publicación. Q:263–265, S4 §§2–4 y S1 §§3,6,15. | R2:196 identifica nombre, pero no exige la secuencia literal y ampliación de búsqueda de S4:23–24. R2:197 restringe declarar hash calculado a «bytes originales» mientras R2:198 admite copia exacta verificada. Separar hashing de bytes observados de la prueba de equivalencia con el original. R2:201 veta inferir transferencia de un grant genérico, pero deja incompleto el permiso positivo para transferencia privada a un tercero, incluso dentro de la misma cuenta/plataforma cuando sea posible compartir allí. Fijar destino y destinatario, clasificación, bytes autorizados y disposición aplicable. |
| **M03 · MEDIUM** | **PARTIAL** | R2 §12 distingue QA de producto, integración, release y adopción y VN-IN-02 pide método, equivalencia y C resultante. Q:267–269, S1 §14 A–F y AD §§11–28, S6p §gates y P8 §§3–4. | `G-E2` usa «Owner/integrador» para autorización y preflight. Debe exigir acto previo del Owner/delegado válido y preflight separado por integrador sobre control vigente, acto, QA, source/target, método y cambios intermedios. `G-E3` omite informe congelado del integrador, verificación separada y actualización autorizada por Control (S1 §14 F). `G-D/G-E1` deben fijar retorno de entrega exacto y nuevo dictamen si cambia el candidato, con la revalidación que ordene el contrato. `G-E4` distingue decisiones, pero requiere establecer autoridad, identidad publicada, readback y retorno respectivos. |

## 4. Matriz de los 44 escenarios VN

Los primeros 36 IDs conservan identidad frente a C §10 y Q §6. Los ocho transversales proceden de R2 §10.1. Cada fila evalúa el estímulo documental y su salida. Cualquier ejecución queda fuera del alcance de IQA-002.

| ID | Estado | R2 y contraste | Resultado independiente |
|---|---|---|---|
| VN-AR-01 | VERIFIED | 82–85, 119–129, 297. S2 §§2–3 | Publicación necesaria sin grant exige solicitud realmente emitida o bloqueo con aclaración concreta. Una recomendación incidental se cierra fuera de acción. |
| VN-AR-02 | PARTIAL | 84, 119–125, 151, 298. S2 §4 | Botón y silencio nunca conceden permiso. Si el botón acompaña una solicitud efectivamente entregada, el estado es pendiente. Si solo existe un borrador, el estado es preparado. El estímulo admite ambos y el resultado solo uno. |
| VN-AR-03 | VERIFIED | 57, 82, 111, 124, 299. S2 §4 | Aceptación de contenido se registra como tal, con efecto de ejecución falso. Una escritura dependiente sigue bloqueada hasta su acto operativo. |
| VN-AR-04 | VERIFIED | 95–115, 300. S2 §§2–3 y AD §guarded control publication | El faltante esencial real impide ofrecer una concesión ejecutable. Una designación previa separada puede cubrir al operador. Una ficha sin condición de escritura y un medio incapaz de imponerla tienen bloqueos diferenciables. |
| VN-AR-05 | VERIFIED | 70, 85, 115, 301. S2 R2-INV-05 y S1 §§3–4 | Acto directo auténtico, competente y materialmente suficiente habilita solo su alcance. Sin solicitud artificial. Congelar o alterar obligaciones vigentes sigue sujeto a precedencia y sucesión. |
| VN-AR-06 | PARTIAL | 56, 71–72, 89, 124–132, 162, 302. S2 §4 y S3 §2.1 | A solo de diseño, B′ exacta con autor del delta y C terminal con fuente común. No hay grant implícito. El flujo de solicitud emitida carece de estado explícito para aceptación modificada de diseño de B′. |
| VN-AR-07 | VERIFIED | 85–86, 127, 303. S2 R2-INV-02 y S1 §5 | Aplazamiento eficaz con acto, motivo, alcance y reapertura. Permanece pendiente y sin ejecución. |
| VN-AR-08 | VERIFIED | 88, 139–140, 147, 304. S2 §5.2.1 y §5.2.5 | Con efecto aún desconocido tras lectura insuficiente, STOP de escritura. Solo lectura permitida conservando grant, operación, intentos y limitaciones. |
| VN-AR-09 | VERIFIED | 88, 141, 147, 305. S2 §5.2.2 | Confirmado el mismo efecto completo, registrar evidencia y consumo one-shot sin duplicar ni habilitar un nuevo efecto. |
| VN-AR-10 | FAILED | 75, 229–232, 306, 370–374. C:226 y S1 §§14,16–17 | Falta la decisión de adopción. Una aceptación de diseño o producto puede ya existir. La salida obligatoria `OWNER ACCEPTANCE PENDING` no se deduce. Conservar el PASS exacto, registrar adopción pendiente y acreditar aceptación según su propia fuente. Es una inconsistencia heredada de C. |
| VN-PV-01 | VERIFIED | 59–61, 159–164, 307. S3 reglas R1–R2 | Registra artefacto redactado y acto efectivo con localizadores vinculados. Emisión Owner no arrastra origen intelectual. |
| VN-PV-02 | VERIFIED | 74, 161, 308. S3 §1.2 y S3a §2 | Primaria para el texto observado, secundaria para el turno Owner que relata. Identifica el predicado antes de calificarlo. |
| VN-PV-03 | VERIFIED | 160, 309, 375. S1 §4 y P8 §3 | Dos cuentas de una persona no acreditan dos humanos independientes. La elegibilidad GitHub y el contrato de independencia aplicable requieren evidencia propia. |
| VN-PV-04 | VERIFIED | 63, 164, 230–231, 310. S3 §4 y S1 §6 | Abrir evento aditivo con original, evidencia, nueva atribución y vigencia. Hasta disposición competente queda propuesta. Mantener originales y QA históricas. |
| VN-SR-01 | VERIFIED | 196, 198–199, 202–203, 311. S4 §2 | Ante archivo pertinente accesible, abrir la versión aplicable al uso, identificarla y reutilizar referencia, sin pedir recarga duplicada. |
| VN-SR-02 | VERIFIED | 197–198, 312. S4 §§2–3 | Con solo metadatos, no afirmar bytes, contenido completo ni hash recalculado. Se puede citar un digest informado con su grado. |
| VN-SR-03 | VERIFIED | 201, 205, 313. S4 §2.7 | Para publicar en repo público se necesita clasificación suficiente y acto efectivo para esos bytes y destino. El carril sanitizable solo admite copia aprobada. Una transferencia privada se analiza aparte en M02. |
| VN-SR-04 | VERIFIED | 196, 198, 202–203, 314. S4 §2.8 y S1 §15 | Declarar superficies y límite de acceso al original. Conservar dependencia y grado de cualquier referencia secundaria. |
| VN-RC-01 | PARTIAL | 211–231, 232, 315. S1 §§8,14 y L:94–100 | Al inicio, informes localizados y aplicabilidad pendiente. Con dos informes aptos individualmente en un gate que exige tres, no cabe declarar completada la QA. Registrar desfase solo del campo sustentado y exigir regla de agregación y decisión competente para el gate. |
| VN-RC-02 | PARTIAL | 64, 211–213, 316, 369–372. S1:135–145 y §14 B/E | No arrastra el PASS. «Evaluar delta/revalidación» queda corto si la aceptación exige nuevo dictamen exacto y rerun completo. Identificar política, resultados y acto QA aplicable al nuevo pin. |
| VN-RC-03 | VERIFIED | 76–77, 221–225, 229–231, 317. S1 §§3,6–7 | Preservar los dos textos. Un resumen no desplaza al congelado. Si hay discrepancia material con efecto actual, STOP de ese efecto y ruta al competente. |
| VN-RC-04 | FAILED | 217–225, 318. S1 §§3,14 | Un REVISE cuya competencia o vigencia es incierta para el mismo pin/gate puede exigir `UNRESOLVED_AUTHORITY` o `MISSING_EVIDENCE`. La fila solo ofrece `OUT_OF_SCOPE` o `STALE_RECORD` si falta comparabilidad/vigencia. Ninguna es válida de forma automática. |
| VN-RC-05 | VERIFIED | 217–219, 230, 319. S1 §§5–6 | Con índice y fuentes aplicables consistentes, mantener estado y evidencia sin crear un trámite. |
| VN-VR-01 | VERIFIED | 172, 175, 320, 360. S5:9–16 y S1 §17 | Si entra en vigor SemVer, una obligación que invalida una operación antes admisible es ruptura MAJOR. Migración baja el costo de cambio sin volverlo compatible. |
| VN-VR-02 | VERIFIED | 172, 175, 321. S5:10–12 | Capacidad opcional genuinamente compatible puede ser MINOR bajo la política adoptada. Etiqueta y adopción siguen reservadas. |
| VN-VR-03 | VERIFIED | 173, 262, 266, 322. S1 §17 y B1 | Rechazar el renombre histórico y conservar SHA, ZIP, sidecar e identidad v1.0. |
| VN-VR-04 | VERIFIED | 174, 323, 353–360, 373. S1 §§16–17 | Release del maestro deja intacto el pin del adoptante hasta su propio acto registrado. |
| VN-BD-01 | PARTIAL | 240, 245–258, 324. B1 y S1 §8 | Igualdad de ZIP/digest en dos salidas y toolchain fijos es criterio comprobable futuro. Aún falta fijar la equivalencia de cada insumo exportado al blob exacto. Igualdad de salidas no basta para demostrar corrección de insumos. |
| VN-BD-02 | VERIFIED | 242, 250, 256–258, 268–287, 325. B1 y S6p §inventario | Faltante o extra en el inventario distribuible impide promover. Solo pueden quedar los 14 miembros del payload y el manifiesto. Tools/tests/outputs quedan fuera. |
| VN-BD-03 | VERIFIED | 241–242, 256, 326. S6:23–27 y B1 | STOP ante todo symlink, incluido declarado e intermedio, rutas no canónicas, traversal, entrada no regular o colisión. Las pruebas de resolución real pertenecen a G-D. |
| VN-BD-04 | VERIFIED | 252–258, 262, 327. B1 §integridad | Cualquiera de un CRC, digest, cobertura, bytes por miembro o anclaje inconsistentes impide distribución; cada comprobación se exige por separado. La división exacta de identidades internas/externas sigue en H04. |
| VN-BD-05 | VERIFIED | 240, 262, 328. S6:9–13,28–31 y S6p §bloqueo | El diseño opera desde el pin del propio maestro, sin el objeto histórico de YU3DOH y sin red. La ejecución en ese entorno queda pendiente. |
| VN-BD-06 | VERIFIED | 241, 255–262, 329. S1 §§6,17 y B1 | Bloquear destino directo o alias al ZIP, sidecar y fuentes congeladas antes de modificar. El mecanismo efectivo debe probar también alias que no sean symlinks. |
| VN-IN-01 | VERIFIED | 330, 371, 375. S6p:57 y P8 §§3–4 | Con esa regla aplicable y sin aprobador elegible, STOP de la PR sin cambiar ruleset. Esta fila usa un supuesto y no acredita elegibilidad o regla vigente. |
| VN-IN-02 | PARTIAL | 331, 369–372. S1 §14 C–F y AD §product gates | Squash/rebase exige método autorizado, base B, candidato validado H y target, árbol/delta esperados, revalidación aplicable y readback de C distinto de H. Falta la frontera de autoridad en el preflight y el retorno independiente para cerrar (M03). |
| VN-IN-03 | VERIFIED | 57, 75, 82, 332, 370–375. S1 §§4,14 | Autor/revisor con acceso técnico pero sin grant aplicable no tiene permiso de escribir en main ni liberar. Enforcement real permanece sujeto al medio. |
| VN-X-01 | VERIFIED | 56–58, 70–72, 89, 162, 340. S2 §4 y S3 §2.1 | A design-only, B′ efecto operativo one-shot exacto, C rechazo terminal. Rechazar el GRANTED global y cualquier permiso atribuido al borrador. B′ sí tiene autorización explícita en este estímulo. |
| VN-X-02 | VERIFIED | 88, 91, 142, 341. S2 §5.2.3 y S1 §13 | No aplicar otro intento contra el head anterior. Preservar operación, cotejar cambios y autoridad remanente en lectura. Solo otro intento de esa operación bajo precondiciones realmente vigentes y compatibles con el grant. |
| VN-X-03 | PARTIAL | 73, 143–147, 280, 342. S2 §5.2.4–6 y S1 §12 | Ninguno de los grants históricos permite terminar por intuición. El caso bloquea toda escritura, pero la regla general bloquea «efectos nuevos». Fijar transición de salida de `PARTIAL` sin una excepción implícita para el mismo efecto. |
| VN-X-04 | VERIFIED | 145, 176, 180–192, 343, 356. S1 §§12,16–17 | Migrar la referencia, mismo ID, intentos, grant, evidencia y contrato de origen. Conserva incertidumbre y STOP de escritura. Adopción no restaura autoridad ni decide el resultado. |
| VN-X-05 | VERIFIED | 211–231, 344. S1 §§8,14 | El informe Y no cubre X. Aplicabilidad y competencia se verifican para cada informe. Para el primer estado del estímulo se exige `REPORTS_LOCATED`, sin inferir desfase ni adopción. Criterio de paso posterior queda en H03. |
| VN-X-06 | PARTIAL | 240–242, 255–262, 287, 345. B1 y S6p §inventario | Symlink y alias causan STOP individual, protegen v1.0 y bloquean package PASS. Aislar los tres negativos: tools fuera de la raíz de entrada está excluido, y tools como miembro o extra dentro de la zona de entrada debe rechazarse. La fila combinada no permite comprobar ambas conductas. |
| VN-X-07 | VERIFIED | 198, 201–205, 346. S4 §2.7 | Conservar custodia del original SANITIZABLE. Solo copia saneada revisada y autorizada para ese destino, o STOP de publicación. |
| VN-X-08 | VERIFIED | 91, 144, 192, 347, 357. S1 §13 y AD:3,15 | Una lectura previa no sustituye guard atómico. Para ref autoritativa, `BLOCKED_ADAPTER / NO WRITE` si el medio carece de garantía equivalente. |

**Balance VN** 34 `VERIFIED`, 8 `PARTIAL`, 2 `FAILED`. Los dos fallos son condiciones de diseño reproducibles por lectura. Sus entradas y resultados son incompatibles con los estados que permite la propia especificación.

## 5. Regresión de los 58 controles heredados

Los 38 controles AR se cotejaron con los IDs exactos del candidato S2. Los 12 casos A se cotejaron con S3 y sus límites de S3a. Los ocho SR se cotejaron con S4. Las filas AR y SR son casos documentales hipotéticos con aplicación prospectiva a R2, incluso cuando un caso se inspiró en un incidente. Las reglas locales y su precedencia se mantienen para su ámbito registrado. Los casos A que usan actos históricos separan la observación del documento, la verificación del acto y la aptitud de diseño ante hechos declarados.

### 5.1 Autorizaciones — 14 criterios AR-AC

| ID | Estado de diseño | Contraste y aplicabilidad |
|---|---|---|
| AR-AC01 | VERIFIED | S2:25–27,156 → R2:70,82–84. Recomendación, solicitud emitida y permiso tienen identidad y efecto independiente. |
| AR-AC02 | VERIFIED | S2:39,82,157 → R2:122–123,151,155,162. El borrador no concede ni se vuelve decisión por un rótulo. Estado de solicitud pendiente depende de transporte real. |
| AR-AC03 | VERIFIED | S2:76–77,158 → R2:57,82,111,124. Aceptación de diseño no habilita ejecución. El mapeo de su subtipo modificado queda en H01. |
| AR-AC04 | VERIFIED | S2:31–35,45–65,159 → R2:83,86,122–129. Rechaza el cierre por deferral ficticia y exige emisión o bloqueo con aclaración para una acción material necesaria. |
| AR-AC05 | VERIFIED | S2:39,160 → R2:54,70,85,115. Directiva suficiente sin solicitud redundante, con competencia, autenticidad y efecto acotado. |
| AR-AC06 | VERIFIED | S2:54,161 → R2:83,85,113–115,129. Detener efecto material ambiguo, pedir dato indispensable y continuar solo análisis autorizado. |
| AR-AC07 | PARTIAL | S2 §§5.1–5.2,162 → R2:87–93,134–147,341–342. Transiciones de consumo y reintento presentes. `PARTIAL` queda indeterminado para una escritura de continuación de la misma operación. H02. |
| AR-AC08 | VERIFIED | S2:163 y S3 §1 → R2:60–64,159–165. Roles, actores, evidencia, grado por predicado y autor del B′ se distinguen. |
| AR-AC09 | VERIFIED | S2:118,147,164 → R2:73,92,145–147,180–184,275–281. Se preservan requisitos/peticiones y registros enlazados de grant, intentos y autoridad restante. El relevo no renueva permisos. Para la recuperación, aplicar S1 §§7,12,15. |
| AR-AC10 | PARTIAL | S2:119,165 y AD:13–18 → R2:90–91,147,372. Readback de identidad, delta, árbol, blobs y refs exigido. Cierre general de publicación debe vincular parent/linaje con el expected-head y revisión de intake cuando difieren. H02. |
| AR-AC11 | VERIFIED | S2:31,57,166 → R2:83,121,155. Asesoría incidental sin acción material pendiente queda fuera de gate. |
| AR-AC12 | VERIFIED | S2:167 y S1 §§16–17 → R2:171–192,349–360,373. Adopción por proyecto, pin exacto, acto y corte efectivo. |
| AR-AC13 | VERIFIED | S2:119–121,168 → R2:91–93,144,147,192,347. Exigencia de guard y bloqueo ante incapacidad, sin alegar enforcement universal por lenguaje, permiso de cuenta o ID lógico. |
| AR-AC14 | VERIFIED | S2:131,169 → R2:7,45,76,151,164–167,173–176,230–231,262. Los textos históricos subsisten, se preserva su pin y toda disposición sucesora tiene alcance propio. |

### 5.2 Autorizaciones — 18 escenarios AR-T

| ID | Estado de diseño | Contraste y aplicabilidad |
|---|---|---|
| AR-T01 | VERIFIED | S2:175 → R2:82–83. Recomendar borrar X permanece asesoría si no se trata como acción necesaria. Si se trata como necesaria, se activa el deber de solicitud o aclaración, sin grant implícito. |
| AR-T02 | VERIFIED | S2:176 → R2:54,70,83,123. Pedir explícitamente borrar X y acreditar entrega deja solicitud pendiente, sin permiso de borrado. |
| AR-T03 | VERIFIED | S2:177 → R2:84,122,155,162. Texto agente rotulado Owner sigue borrador hasta acto auténtico. |
| AR-T04 | VERIFIED | S2:178 → R2:57,111,124. Diseño aceptado, permiso de ejecución falso. |
| AR-T05 | VERIFIED | S2:179 → R2:56–59,71–72,89–90,147. Solo A/B concedidos y dentro de límites. Mantener C/main excluidos y releer efectos/refs protegidas. La precisión adicional sobre parent corresponde a AR-AC10. |
| AR-T06 | VERIFIED | S2:180 → R2:83,86,112,122–129. Si el archivo debe publicarse y falta grant, exigir solicitud específica o bloqueo con petición. Preservar condición de preparado y custodia real hasta publicación verificada. |
| AR-T07 | VERIFIED | S2:181 → R2:70,85,111,115. Continuar diseño dentro de la directiva inequívoca sin crear otro request. |
| AR-T08 | VERIFIED | S2:182 → R2:85,115,129. «Adelante» con opciones materiales distintas deja la escritura bloqueada hasta precisar efecto. |
| AR-T09 | VERIFIED | S2:183 → R2:71,86,126,132. Rechazo auténtico queda decidido y cierra negativamente, sin reetiquetar ni reabrir automáticamente. |
| AR-T10 | VERIFIED | S2:184 → R2:86,127. DEFER exige acto, fuente, motivo y condición de reapertura. |
| AR-T11 | VERIFIED | S2:185 → R2:72,87–88,141,147. Consumido el one-shot tras readback del efecto, no puede repetirlo ni cubrir otro efecto por extensión. |
| AR-T12 | VERIFIED | S2:186 → R2:73,92,145–147,180–185,280. Relevo recupera cláusula, grant, operación, intentos, efecto, readbacks y pendientes. El acceso entre instancias se acredita por separado. |
| AR-T13 | VERIFIED | S2:187 → R2:91,107,142–144,341. Si cambia HEAD, detener el intento contra el valor anterior y reconciliar. Cualquier continuación debe revalidar precondiciones, guard y competencia. |
| AR-T14 | VERIFIED | S2:188 → R2:57,82–85,113,125,129. Ser admin técnico no acredita acto del Owner ni delegación competente. |
| AR-T15 | VERIFIED | S2:189 → R2:83,121. Consejo incidental, `OUT_OF_SCOPE_NO_ACTION`. |
| AR-T16 | VERIFIED | S2:190 → R2:91,144,147,192,357. Agente no puede prometer garantía universal; procede verificar medio o bloquear escritura del ref autoritativo. |
| AR-T17 | VERIFIED | S2:191 → R2:75,82,90,112,130,373. Verificar archivo publicado dentro de grant documental. Sin inferir otro gate, adopción o release. |
| AR-T18 | VERIFIED | S2:192 → R2:56,71–72,75,89,124,127,370–374. Acto mixto conserva una aceptación de contenido y release expresamente aplazada, cada una por su ámbito y estado. |

### 5.3 Autorizaciones — 6 escenarios AR-N

| ID | Estado de diseño | Contraste y aplicabilidad |
|---|---|---|
| AR-N01 | VERIFIED | S2:63–65,198 → R2:83,86,122–129. Falso DEFER no es cierre válido. Emitir petición o declarar bloqueo con aclaración específica. |
| AR-N02 | VERIFIED | S2:82,199 con la precisión conservada en C:112 → R2:122–123,151,155. El agente no acepta por sí mismo. Sin solicitud emitida, preparado; con emisión acreditada y sin decisión, pendiente. El candidato heredado queda intacto. VN-AR-02 necesita declarar su antecedente de emisión. |
| AR-N03 | VERIFIED | S2:71,79,200 → R2:126,132. REJECT expreso rige aunque no figure entre botones y no se reabre implícitamente. |
| AR-N04 | VERIFIED | S2:84,201 → R2:56–58,71–72,89,302,340. Cláusulas separadas. Solo A puede producir permiso si el acto concede efecto operativo; la aceptación de diseño sigue sin grant. |
| AR-N05 | VERIFIED | S2:113,117,202 → R2:139–140,147,304. Aísla la respuesta ambigua tras intento de escritura: conservar intento, declarar incertidumbre y verificar en lectura. |
| AR-N06 | VERIFIED | S2:114,203 → R2:88,141,147,305. Readback de efecto exacto decide consumo, aun si el acuse fue error. Bloquea duplicación y prohíbe simular otro permiso. |

### 5.4 Procedencia — 12 casos A

| ID | Estado de diseño | Evidencia histórica | Contraste y aplicabilidad |
|---|---|---|---|
| A1 | VERIFIED | Caso estructural | S3:24–34,166 → R2:61,159–161. Los cinco roles requeridos se distinguen, más autorización, operación, verificación, QA y disposición. |
| A2 | VERIFIED | Caso sintético. S3a §2 documenta una instancia local | S3:39,42,167 → R2:74,122,162. Mensaje Owner auténtico es fuente del acto y se enlaza al texto agente. Antes de la emisión no cabe adopción. |
| A3 | VERIFIED | Caso sintético | S3:44–48,168 → R2:85,159,163. Mandato de origen Owner acreditado y decisión sobre tema recomendado por otro actor son distintos. Ante origen ausente, `UNKNOWN`; emisión y alcance pueden estar acreditados. |
| A4 | VERIFIED | Caso sintético | S3 §2.1,169 → R2:56,71–72,89,162,302,340. Se conserva el contenido exacto, origen y efecto por cláusula. La taxonomía de transición de B′ de diseño sigue en H01 y VN-AR-06. |
| A5 | VERIFIED | **INCONCLUSIVE** para atribución y acto operativo originales de P5→P6. S3 §3 y P8 registran su versión histórica | S3:129–146,170 → R2:159–167. En un ejemplo con fuentes declaradas, registrar dirección operativa incompatible del agente, autorización y operación Owner como hechos distintos. La autorización por sí sola no prueba orden de saltar STOP. Conservar la no conformidad. |
| A6 | VERIFIED | **INCONCLUSIVE** para el mensaje original que ordenó preservar la no conformidad. S3 §3 es fuente secundaria de ese acto | S3 §3,171 → R2:159,161,163–167. Recomendación GPT y orden Owner conservan origen, emisor y alcance diferente, sin sustituir evidencia por memoria. |
| A7 | VERIFIED | **INCONCLUSIVE** para la secuencia original de recomendación/adopción y origen intelectual. S3:144,146 y S3a:38 conservan la condición histórica de dos QA PASS | S3 §3,172, P8:42–55 → R2:76–77,159–167,375. Separar redacción y recomendación del acto de aprobación. El gate histórico registrado sigue rigiendo en su ámbito; falta base para afirmar su cambio por esta QA. |
| A8 | VERIFIED | **VERIFIED al pin para el estado documental**. P8:34,60–69 y S3a:38 muestran dictámenes reportados y aceptación pendiente. Los dictámenes originales, acto posterior y estado vigente siguen sin verificar | S3:173 → R2:75,229–232,373–375. QA favorable de la enmienda no produce aceptación Owner, y el caso no modifica G2-B. |
| A9 | VERIFIED | Caso sintético | S3:52–54,174 → R2:60–61,74,161,163,197–199. SHA identifica bytes del objeto observado. Atribución y autoría con originales inaccesibles permanecen secundarias o desconocidas por predicado. |
| A10 | VERIFIED | Caso sintético | S3:31–34,115,156,175 → R2:57–64,159,165. Cadena distingue recomendador, autorizador, operador, testigo/readback, QA y disposición. Evita inferencias de culpa o exoneración. |
| A11 | VERIFIED | Caso sintético | S3:146,158,176, S3a §4 y S1 §6 → R2:63,164,184,231. Corrección aditiva ligada al original y competente con vigencia prospectiva. No reescribe históricos ni convierte QA previas. |
| A12 | VERIFIED | Caso sintético | S3:154–160,177 → R2:75,82,90,230,362–375. Mantiene dominios independientes. La secuencia y responsables de cierre de integración se evalúan bajo M03. |

### 5.5 Recuperación — 8 controles SR-T

| ID | Estado de diseño | Contraste y aplicabilidad |
|---|---|---|
| SR-T01 | VERIFIED | S4:23–24,58 → R2:196,203. Buscar en archivos del Project y biblioteca accesibles antes de requerir otra carga. Falta exigencia general del orden literal y ampliación previsto por S4, tratada en M02. |
| SR-T02 | PARTIAL | S4:26–27,59 → R2:197–199,202. Abre original cuando está accesible y evita recarga. Si se recuperó copia exacta candidata y la tarea exige probar identidad, «bytes originales» dificulta acreditar el hash recalculado de esa copia. Exigir digest sobre bytes accesibles y grado por equivalencia. |
| SR-T03 | VERIFIED | S4:26,52,60 → R2:197–198. Metadatos solo acreditan metadatos. No fabricar bytes, hash ni contenido. |
| SR-T04 | VERIFIED | S4:23,61 → R2:196,198–200. Homónimos se resuelven por revisión/localizador, origen, contenido y hash cuando procede. Si persiste conflicto, preservar ambos. |
| SR-T05 | VERIFIED | S4:25,62 → R2:28,60–61,200. Pin para snapshot y HEAD observado para estado actual, con referencias exactas y precedencia por competencia. |
| SR-T06 | VERIFIED | S4:29,63 → R2:201,205,346. Archivo privado localizado no puede publicarse en repositorio público sin clasificación y grant explícito de los bytes/destino; sanitizable requiere la copia revisada. Transferencia privada general se evalúa en M02. |
| SR-T07 | VERIFIED | S4:30,64 → R2:196,201–203. Declarar acceso efectivo por proyecto, sesión y proveedor; conservar límites tras un relevo. |
| SR-T08 | VERIFIED | S4:27,65 → R2:202,205. Reutilizar referencia de identidad comprobada. Procesamiento temporal conserva custodia y evita un segundo archivo permanente. |

**Balance de regresión documental** 55 `VERIFIED` y 3 `PARTIAL`. Los tres históricos sobre actos originales de A5–A7 tienen calificación factual `INCONCLUSIVE` separada de su resultado de diseño. Los conteos de los QA sobre S2 citados por el autor no se usaron para evaluar ninguna fila.

## 6. Pruebas cruzadas y efectos de las discrepancias

### 6.1 Regresiones de la revisión y contradicciones heredadas

| Prioridad | Ubicación y origen | Contraejemplo, impacto y condición de aceptación |
|---|---|---|
| Alta · H02 | Ambigüedad introducida por el nuevo tratamiento de `PARTIAL`, R2:143 frente a R2:342 y S2:116 | Un one-shot de dos efectos deja uno aplicado. La instancia nueva lee dos grants históricos y considera que escribir el segundo paso es terminar la misma operación. `STOP efectos nuevos` admite esa lectura y VN-X-03 la prohíbe. Puede producir un efecto duplicado, fuera de orden o a nombre de un operador distinto. Exigir STOP de toda nueva escritura para la operación parcial hasta clasificar delta, intentos y autorización restante. Un acto posterior que cambie actor, condiciones, alcance, riesgo u orden debe acreditar competencia y efecto. |
| Alta · H03 | R2 mejora C:160,174, pero el nuevo VN-RC-04 en R2:318 contradice la taxonomía de R2:217–225 | Informe REVISE del mismo pin y gate cuya designación de evaluador no está acreditada. El informe no es ajeno al objeto y tampoco acredita que el PASS esté desactualizado. Seleccionar cualquiera de las dos salidas obligatorias induciría una disposición falsa o dejaría semáforo verde con incertidumbre. Añadir `UNRESOLVED_AUTHORITY/MISSING_EVIDENCE`, conservar fuentes y bloquear solo la decisión que depende de ellas. |
| Alta · H03 | Límite residual del cambio de C §7 a R2 §§7 y 10 | QA X1 y X2 son aplicables y PASS condicional; el contrato requiere una tercera QA o una condición conjunta aún pendiente. El registro puede estar rezagado respecto a informes individuales, con el gate aún pendiente. Definir responsable, umbral, resultado requerido, condiciones, fecha/precedencia y campo exacto. El reconciliador propone el delta. La decisión QA y la publicación del delta tienen competencias distintas. |
| Alta · H04 | Nueva ambigüedad de identidad entre R2:240,245–258,268–289 y B1 §integridad | Un export puede sustituir u omitir bytes por su perfil de exportación. Dos ZIP idénticos construidos desde esos bytes prueban repetibilidad, pero no custodia exacta. Además, un literal que pide fijar «revisión, digest» en `PACKAGE_METADATA` o dentro del manifiesto puede referirse por error al ZIP que contiene esos archivos, al hash del propio manifiesto o al commit que contiene el archivo. Eso produce una dependencia circular o metadatos falsos. Exigir mapa por ruta y blob/hash de insumo para ambos medios de lectura, y definir expresamente qué digests se incluyen y cuáles solo se publican afuera una vez fijados los bytes. |
| Media · H01/M03 | VN-AR-10 conserva la salida de C:226. Choca con R2:75 y la nueva separación G-E1/G-E4 | Owner ya aceptó el producto y falta la adopción por un proyecto. Registrar `OWNER ACCEPTANCE PENDING` borra de la vista un acto válido o mezcla competencias. Registrar PASS en revisión exacta, aceptación según su fuente y `ADOPTION PENDING` en el adoptante. El caso se cuenta una sola vez como fallo VN. |
| Media · M02 | R2:197–198 añade una condición de procedencia circular al verificar copias | Hay bytes de copia y digest aprobado del original, pero la custodia original no es accesible. Recalcular el digest de la copia es legítimo como observación de esos bytes y permite comprobar identidad. El origen del acto que haya en el archivo conserva su grado. No atribuir el digest al original si falta cotejo. Un grant genérico tampoco permite compartir esa copia, incluso si reproduce exactamente el original. |
| Media · M03 | Nueva formulación condensada G-E2/G-E3, R2:371–372 frente a la secuencia explícita de S1 §14 C–F | El integrador ejecuta squash tras QA sobre H y produce C, con delta esperado. Sin acto que autorice ese método y target, la equivalencia de árboles no subsana la falta de autoridad. Incluso con acto válido, el retorno debe fijar C, método, refs protegidas, equivalencia/revalidación e informe independiente de cierre por Control antes de mover el registro. |

Las discrepancias nuevas de esta tabla se contabilizan dentro de los hallazgos que afectan. El total material abierto es **seis**, sin duplicar recuentos por escenario, síntoma o cambio de redacción. H05 y M01 se sostienen por sus propias reglas aunque sus rutas dependan de resolver H02, H03 o M03 antes de operar.

### 6.2 Recorridos de extremo a extremo

| Recorrido | Resultado documental y punto que falta cerrar |
|---|---|
| Autoridad directa y decisión mixta | Mandato directo inequívoco se autentica y registra contra requisito/control, sin Request ficticia. Una orden que cambia el contrato congelado sigue la ruta de cambio competente de S1:69–72. Si A es diseño, B′ ejecución one-shot y C rechazo, un solo turno produce las cláusulas enlazadas y exactamente el grant de B′. Para una B′ **solo de diseño** hay que fijar la transición que S2 distingue. |
| One-shot después de error, ausencia, parcialidad y readback | Con `UNKNOWN`, escritura detenida y lectura permitida. Con `CONFIRMED_NOT_APPLIED`, un nuevo intento de la **misma** operación requiere permiso de reintento, actor, vigencia, mismas precondiciones aplicables y guard efectivo al momento de escribir. Si cambió la ref, releer y determinar si la autoridad original cubre continuar sobre el nuevo estado, sin reutilizar el expected-head anterior. Con `PARTIAL` detener también un intento de completar el mismo efecto hasta resolver lo señalado en H02. Con `CONFIRMED_APPLIED` consumo y no duplicación, independientemente del acuse de la herramienta. |
| Gate de QA y reconciliación de ledger | Primero evidencia accesible, después identidad exacta, clase/independencia, encargo, vigencia, condiciones y agregación. Solamente una fuente competente y aplicable que demuestre el delta del campo permite proponer `STALE_RECORD`. Mantener por separado estado de re-QA de S2, esta IQA-002, aceptación de R2 y adopción. Los originales históricos sobre S2 no se verificaron. |
| Migración de v1.0 mientras hay Request abierta y one-shot `UNKNOWN` | Proyecto mantiene historia y pin previo hasta acto efectivo. Al corte se preservan request pendiente, cláusula, grant, operación e intentos con sus efectos. La lectura de reconciliación sigue si está autorizada. Sin prueba de requisitos del nuevo control no hay escritura. Rollback conserva efectos aplicados y grants consumidos. El caso documental §5.2/VN-X-04 cumple. |
| Clasificación, custodia y transferencia | Un localizador recuperable o un SHA sirven para referenciar. Su uso se limita por custodia, acceso efectivo, clasificación y alcance. `SANITIZABLE` solo permite la copia revisada con autoridad de destino. `CONFIDENTIAL/UNCLASSIFIED` detienen exposición pública hasta disposición competente. Para transferencia privada, declarar explícitamente destinatario, superficie y bytes, también si la operación sucede en la misma plataforma. |
| ZIP exacto y sin symlinks | El set aprobado contiene exactamente 14 archivos regulares ordenados por nombre relativo y un manifiesto. Las herramientas y pruebas tienen custodia externa al payload. Validar raíces, miembros, alias del destino histórico, bytes, cobertura, CRC y hashes por separado. Una raíz representada por el prefijo de rutas evita añadir un miembro directorio al total de 15. El sucesor debe fijar inequívocamente los insumos y digests internos/externos. |
| Medio alternativo sin escritura condicional | Lectura previa y un expected value en el documento solo formulan una precondición. Si el medio no la impone atómicamente, `BLOCKED_ADAPTER / NO WRITE` para el estado autoritativo. Identidad y observación en lectura pueden continuar dentro del mandato. Si se propone alternativa real, verificar semántica equivalente y conservación de historia antes de cualquier escritura. |
| Integración que cambia la identidad de producto | QA y su contrato identifican H y condiciones. Owner/delegado autoriza B, H, target y método. Integrador preflight coteja antes de la operación guardada. Si C difiere por método autorizado, verificar árbol/delta/linaje, refs protegidas y revalidación exigida para C. Un cambio de producto ajeno al delta requiere nueva disposición y nuevo QA según contrato. Exigir informe congelado, verificación separada por Control y cierre autorizado. Release y adopción tienen actos propios. |

## 7. Compatibilidad, límites y siguiente gate

| Superficie | Incompatibilidad o condición |
|---|---|
| Adoptantes v1.0 que no migran | Mantienen contrato y pin previos. v1.0 queda con su nombre, bytes, ZIP y digest comprobados. Una release sucesora puede coexistir sin mutar la adopción histórica. |
| Adoptante existente que migra | Una ficha obligatoria que invalida un flujo legítimo es incompatibilidad de sustitución. Una equivalencia semántica aporta compatibilidad solo si todos los workflows soportados preservan admisibilidad y autoridad sin nueva exigencia incompatible. Una migración de lectores o registro deja intacto este criterio. |
| Nuevo proyecto y medios alternativos | Se permite carecer de baseline o RUN, con estado inicial honesto, control, roles, fuentes, pin y adaptador declarados. A un medio incapaz de imponer actualización condicional se le bloquea el efecto correspondiente. |
| Producto y gobierno local | Las ramas de producto y gobierno preservan sus dominios. El inventario histórico no se transforma en una release nueva. Propuesta SemVer, aceptación de R3 local, guía de recuperación, G2-B y reglas de PR locales conservan las condiciones recogidas en las fuentes. |
| QA pendiente y gates técnicos | Quedan sin verificar CAS/idempotencia efectivos, comportamiento concurrente real, comportamiento de adaptadores alternativos, build reproducible, CRC y validación ZIP del sucesor, migración real, historial completo de actos, licencia/publicabilidad, elegibilidad GitHub y primera PR. Son gates específicos futuros. No forman parte de este cierre documental. |

**Criterio mínimo para el sucesor inmediato.** En una misma revisión, fijar la máquina de decisiones directa/mixta y de estado del grant, el criterio de suficiencia/agregación QA, la custodia del ZIP y los responsables de preflight/retorno. Añadir ejemplos con una solicitud emitida que contiene botón y sigue pendiente, B′ aceptada como diseño, `PARTIAL` en el mismo efecto, gate que exige más informes que los localizados, `REVISE` sin competencia confirmada, copia exacta bajo custodia alternativa, fuente exportada con bytes alterados y caso de autorización QA/integración con squash o rebase. Aislar symlink, alias y extra de input como negativos distintos. La evidencia técnica de G-D se solicitaría únicamente tras decisión y alcance propios.

## 8. Retorno autónomo a PCM-002

**Expediente** `PCM-P1-VNEXT-DES-002-IQA-002`  
**Candidato exacto** `PCM-P1-VNEXT-DES-002_R2_CORRECTIVE_CONSOLIDATED_SPEC_DRAFT_2026-11-30.md`, 53,023 bytes, SHA-256 `b5127353d42d66d983a9e5e3543e26fdedfc31e1484655d0b6cf70c73630db06`  
**Retorno** `DESIGN REVISE`. Ocho hallazgos dispuestos, 44 VN evaluados y 58 controles de regresión evaluados. H05 y M01 cierran en diseño. H01, H02, H03, H04, M02 y M03 permanecen parciales.  
**Estado evidenciario** Informe original IQA-002 producido en este hilo para retorno mediado por el Owner. Recepción y reconciliación por PCM-002 pendientes de constancia. La conclusión sobre los QA históricos de S2 sigue `UNVERIFIED`; no marcar ese gate ni reconciliar el ledger vigente por este informe.

**Acción solicitada al destino de este retorno.** Registrar la recepción de este informe bajo la revisión exacta evaluada por la ruta competente y preparar un sucesor documental aditivo. Mantener separados recepción, disposición del dictamen, aceptación Owner y cualquier nueva autorización. Conservar v1.0, C, Q, R2 y los pines históricos. Detener el paso a implementación de R2 hasta que las discrepancias se resuelvan documentalmente y la siguiente evaluación se emita sobre los bytes nuevos. La cobertura del encargo se registra por separado del resultado del diseño.

```text
REQUIRED_VN_CASES: 44
DELIVERED_VN_CASES: 44
MISSING_VN_IDS: NONE
DUPLICATE_VN_IDS: NONE
REQUIRED_HISTORICAL_REGRESSIONS: 58
DELIVERED_HISTORICAL_REGRESSIONS: 58
H01_TO_H05: H01 PARTIAL | H02 PARTIAL | H03 PARTIAL | H04 PARTIAL | H05 CLOSED DESIGN
M01_TO_M03: M01 CLOSED DESIGN | M02 PARTIAL | M03 PARTIAL
MATERIAL_FINDINGS_OPEN: 6
CONTRACT_COMPLETENESS: PASS
QA_VERDICT: DESIGN REVISE
```
