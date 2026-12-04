# Project Control Master — Dictamen independiente focalizado de vNEXT R5

**Encargo** `PCM-P1-VNEXT-DES-005-IQA-005`  
**Fecha** 2 de diciembre de 2026  
**Candidato** `PCM-P1-VNEXT-DES-005 / R5`, 80,424 bytes, SHA-256 `25e0618857fb42d71a1c74157c9b977d55954feab944c6d9bb409b667ada47ea`  
**Autoridad del encargo** Despacho directo del Owner en esta conversación, `GRANTED` para `STRICT READ-ONLY / FOCUSED DOCUMENTARY RE-QA / REPORT ONLY`. El turno que emitió el despacho es posterior a la ficha preparada del ZIP.  
**Evaluador y retorno** Instancia ChatGPT que revisó R4 y emite IQA-005, ajena a la autoría de R5. Se dispuso de los adjuntos binarios y de las copias verificables de los blobs públicos fijados. La separación funcional de autoría y revisión está acreditada en este encargo. La independencia humana y la elegibilidad de revisores de PR no se han comprobado. Retorno a PCM-002 / Project Control Master.

## 1. Dictamen

**`DESIGN PASS` · `M03 CLOSED DESIGN`.** R5 elimina la ambigüedad de R4 sobre la autoridad de cierre de integración. El integrador publica el informe, un verificador designado comprueba la evidencia, Control o un delegado facultado emite la disposición sobre C y el informe exactos, y un publicador con grant propio registra el cierre y relee el índice. Si falta la disposición o su publicación, G-E3 permanece pendiente en el estado que corresponde.

Los **seis casos A–F** tienen una salida exigible por lectura de R5. El contraste focal preserva **H01–H05 y M01–M02**. No se identificó un defecto material nuevo. Este PASS se refiere al diseño exacto de R5 y a la misión de IQA-005. La aceptación del diseño sigue siendo una decisión del Owner en G-C, y la suficiencia de la implementación se evalúa en los gates de producto.

## 2. Paquete, fuentes y verificación de identidad

### 2.1 Objetos de la transferencia

Se abrió la revisión R5 íntegra y se cotejaron R4 y Q4 con las copias examinadas en IQA-004. Coincidieron byte por byte. Se comprobó el CRC del ZIP de transferencia y se calcularon los SHA-256 de los cuatro miembros cubiertos por el manifiesto, del propio manifiesto y del contenedor. Los tres objetos de evaluación coinciden con los tamaños y hashes de la ficha.

| Clave | Archivo | Bytes | SHA-256 calculado |
|---|---|---:|---|
| R5 | `PCM-P1-VNEXT-DES-005_R5_FOCUSED_CLOSURE_CORRECTIVE_SPEC_DRAFT_2026-12-02.md` | 80,424 | `25e0618857fb42d71a1c74157c9b977d55954feab944c6d9bb409b667ada47ea` |
| R4 | `PCM-P1-VNEXT-DES-004_R4_FOCUSED_CORRECTIVE_SPEC_DRAFT_2026-12-02.md` | 76,954 | `9afa9f9f07706b5efaf47020e20d9af5039aef759c3a46cd66265dd28b606eaa` |
| Q4 | `PCM-P1-VNEXT-DES-004_IQA-004_INDEPENDENT_REPORT.md` | 26,429 | `bd54589ef4f4a07e8b3a5a16214e3be92738d701b3eb7f29f80505fc4359fdff` |
| D | `PCM-P1-VNEXT-DES-005_IQA-005_PREPARED_READ_ONLY_ASSIGNMENT.md` | 8,205 | `2e9733b87f7825997575a786fa945423f63f8486c80668ae9dab105239ace30e` |
| M | `PCM-P1-VNEXT-DES-005_IQA-005_TRANSFER_MANIFEST.sha256` | 521 | `daca20a6cc6b92ea53afebebdfee755dc57b53d97326c7775817c46e08449093` |
| ZIP | `PCM-P1-VNEXT-DES-005_IQA-005_PREPARED_TRANSFER.zip` | 72,911 | `78cca35ab8ed1ad91003ae47f22dde3c1f9964a24787bd85db036dc2a723702e` |

### 2.2 Contratos públicos congelados

Se releyeron las copias binarias obtenidas por ruta y commit exactos de `KhaosMagnus/Project-Control` y se recalculó el Git blob SHA-1 de cada una. S1, AD y S2 coinciden con los anclajes de D. Las demás fuentes respaldan el inventario heredado o su alcance, según se indica. `DEV` es `e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6` y `META` es `c5f23b9b1533e616a1593d2b74ae35beb696f026`. Las citas por línea remiten a los objetos exactos aquí identificados.

| Clave | Pin | Git blob SHA-1 verificado | Autoridad y fuente |
|---|---|---|---|
| S1 | DEV | `1ac3689c1e811d1594291afee6b2c1c6efd093d0` | Protocolo v1.0 congelado. §§3–4 fijan alcance y delegación. §§8, 13 y 14 fijan identidad, guarda y verificación posterior. [Protocolo v1.0](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/protocol/GENERIC_PROJECT_CONTROL_PROTOCOL-v1.0.md) |
| AD | DEV | `e2e563106a29ff3ae63a71009ad20035de906b09` | Adaptador GitHub v1.0. Líneas 13–18 y 22–28 sobre expected-head, readback e integración con cambio de identidad. [Adaptador GitHub v1.0](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/adapters/GITHUB_DEFAULT.md) |
| S2 | META | `3e817012a1207eec3fe20a058333724b13b20506` | Diseño local de autorizaciones R2 y 38 controles de regresión. [Diseño R2](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/planning/PCM-GOV-AUTHREQ-DES-002_R2_AUTHORIZATION_GATE_CORRECTIVE_CANDIDATE_2026-11-22.md) |
| S3 | META | `9ed659715a47a199df4b21005382c68678958dc8` | Contrato local de procedencia y casos A1–A12. Esta revisión de procedencia R3 es un artefacto distinto del diseño vNEXT R3. [Contrato de procedencia](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/records/provenance/PCM-GOV-PROV-DES-003_ATTRIBUTION_CONTRACT_R3_CORRECTIVE_DRAFT_2026-11-20.md) |
| S4 | META | `3b83f096e4d5f2f534db116239fae6bdc76902b2` | Guía documental local y ocho casos SR-T. [Guía de recuperación](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/planning/PCM-GOV-RECOVERY-SOURCE-001_PROJECT_LIBRARY_DISCOVERY_CONTROL_2026-11-22.md) |
| L | META | `aea59a8d203107d107a83a0d4b45691f94dcd086` | El ledger al pin acredita la publicación documental de S2 y el estado que se consignó entonces. [Ledger histórico, L94–100](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/REQUEST_LEDGER.md#L94-L100) |

**Límite probatorio.** La revisión se realizó sobre los blobs fijados y los archivos transferidos. Los relatos de re-QA histórica de S2 (R5:35,43,178,272,450) conservan el grado secundario por afirmación, dado que este paquete no aporta los informes originales ni el acto agregador. No se declara PASS histórico ni desfase de L. No se inspeccionaron HEAD actuales ni se ejecutaron builders, pruebas de producto, operaciones en GitHub o actos de aceptación.

## 3. Delta R4 → R5 y resolución de M03

| Superficie | Cambio observado | Prueba de suficiencia |
|---|---|---|
| §2, disposición | R5:63 reserva el emisor de `INTEGRATION_CLOSURE` a Control o delegado con competencia expresa. R4:63 contenía la regla general de disposiciones. | La evidencia de verificación y la decisión de cierre mantienen actor, alcance y acto propios. La proyección en el índice sigue detrás del acto competente, R5:49,63,75. |
| §10, `VN-IN-02` | R5:369 añade los subcasos de V limitado a verificar, D facultado para cerrar y P sin grant de índice. Conserva B/H/C, método, delta, refs y revalidación. | El resultado cambia según la competencia o evidencia que falta. Un grant vigente de P solo es suficiente cuando existe disposición de cierre y se puede demostrar el readback del índice. |
| §12, G-E3 y regla transversal | R5:412,416 elimina el sujeto ambiguo de R4:412. Fija publicación del informe congelado por el integrador, comprobación de fuente, SHA-256 o blob sobre bytes leídos, revisión/hash, decisión sobre C exacto y escritura condicionada posterior. | El contraejemplo de Q4:66–74 queda resuelto en la regla principal y en la fila de aceptación. S1:69–70,81,87–91,220–228 y AD:13–18,24–28. |
| §12.1, matriz y secuencia | R5:418–426 especifica evidencia de competencia, acto permitido y límite de la designación. Separa el cierre pendiente de la publicación del índice pendiente. | Una persona puede ejercer más de una función si el contrato local lo admite y acredita cada alcance, con evidencia y actos distinguibles. Obtener una cuenta capaz o un rol técnico no amplía esos alcances. S1:76–91,210,226. |
| §13 y retorno | R5:430–450 registra la corrección como propuesta del autor y liga R4/Q4 por hash. | Este dictamen se obtuvo del contrato y sus contraejemplos, independientemente de esa matriz. |

### Atribución y resultado exigible

- **Integrador.** Opera bajo autorización E2a y preflight E2b, y publica un informe congelado separado que identifica base B, candidato H, resultado C, destino antes/después, método, linaje, árbol/delta, refs, revalidación y evidencias. El informe queda identificado por revisión y hash de bytes observables. Su publicación no decide cierre. R5:369,410–412,426 y S1:87,220–228.
- **Verificador de evidencia V.** La designación habilita a recuperar el informe, cotejar los bytes, su hash y procedencia, y verificar C, el método, el delta, las refs y el readback. El acto es `INTEGRATION_EVIDENCE_VERIFIED` o una devolución de defectos o límites. R5:412,416,422. S1:135–141,226.
- **Control o delegado D.** La competencia de cierre se acredita con asignación o delegación expresa, vigente y aplicable. La disposición individualiza el informe por revisión/hash y el C exacto tras verificación suficiente. La autorización de integración, la aceptación del producto y la suficiencia conjunta de QA conservan efectos propios. R5:63,75,240,259–262,409–412,423,426. S1:69–70,80–91,220–228.
- **Publicador P.** Recibe una disposición ya emitida, acredita un grant distinto para el índice y una guarda efectiva, publica contra el expected-head aplicable y confirma el índice por readback. El cierre registrado requiere esa confirmación. El rol no amplía permisos sobre refs de producto. R5:91,159,412,416,424,426. S1:199–210,226 y AD:13–18.

## 4. Seis casos adversariales

`DESIGN COVERED` indica que las reglas determinan la salida para las condiciones dadas. Los actores, commits y permisos de estos casos son supuestos del contraste documental.

| Caso | Entrada examinada | Resultado exigible y disposición |
|---|---|---|
| **M03-NEG-A** | V tiene designación solo para comprobar evidencia. C satisface el efecto autorizado y el informe es íntegro. P tiene grant vigente para el índice. Falta acto de Control o D competente. | **DESIGN COVERED.** El retorno de V es evidencia válida. `INTEGRATION_CLOSURE_PENDING / STOP`. La secuencia V→P se bloquea y P no puede publicar el cierre. R5:63,369(a),412,416,422–426. S1:69–70,81,210,226. |
| **M03-NEG-B** | D tiene acceso técnico y designación para verificar. Intenta emitir cierre sin atribución expresa, vigente y específica para hacerlo. | **DESIGN COVERED.** El pretendido acto carece de efecto de cierre, aunque D haya verificado correctamente o figure como revisor. Mantener `INTEGRATION_CLOSURE_PENDING / STOP` y retornar a Control. R5:63,76,369(b),412,416,422–426. S1:69–70,81,89–91,226–228. |
| **M03-POS-C** | D acredita delegación expresa de cierre para esa integración y el informe y C exactos se verificaron de modo suficiente. No quedan condiciones abiertas. | **DESIGN COVERED.** D puede emitir `INTEGRATION_CLOSURE_DISPOSITION` sobre C y sobre el informe identificado por revisión/hash, enlazado al retorno de verificación. Ese acto válido precede a la escritura guardada de P y al readback del índice. R5:63,369(b),412,423–426. S1:69,81,89–91,226. |
| **M03-NEG-D** | Existe acto de cierre competente. A P le falta grant propio, o tiene grant pero carece de guarda condicional efectiva o de readback que demuestre el resultado. | **DESIGN COVERED.** Conservar el acto y sus fuentes. Sin grant o guarda no escribir. Si tras un intento autorizado falta readback, conciliar antes de afirmar el efecto. En ambos casos el índice se mantiene `CONTROL_INDEX_PUBLICATION_PENDING / STOP` y G-E3 sigue pendiente. R5:91,144–149,159,369(c),412,424–426. S1:199–210 y AD:13–18. |
| **M03-NEG-E** | Se ofrece un informe homónimo de revisión distinta, un hash que no se pudo comprobar o un C que no cumple el método, linaje o delta autorizados. Existe una disposición preparada o un revisor técnico. | **DESIGN COVERED.** Ningún supuesto prueba el cierre. Exigir correspondencia con la revisión, el hash observado y el efecto autorizado. Ante discrepancia o evidencia insuficiente, `INTEGRATION_CLOSURE_PENDING / STOP`, conservar evidencias y remitir a su autoridad. Un cierre previo referido a otro C tampoco cubre el C observado. R5:154–159,224–226,369,410–412,422–426. S1:220–228 y AD:24–28. |
| **M03-REG-F** | Antes de aceptar el candidato, H se sustituye por un Y de otro SHA con el mismo árbol. En una integración distinta, autorizada y posterior, squash/rebase produce C distinto de H. | **DESIGN COVERED.** Y requiere nuevo acto QA sobre su SHA exacto y las pruebas que disponga el contrato. C debe satisfacer el método autorizado, linaje, equivalencia, delta y revalidación aplicables. Ante delta ajeno al alcance o revalidación faltante, detener el cierre y remitir la discrepancia a disposición competente y QA aplicable. Un C producido conforme al método se registra por su identidad propia. R5:354,369,407–412,416. S1:133–145,218–228 y AD:24–26. |

## 5. Regresiones de los siete cierres

Se comprobó el diff completo y se contrastaron las superficies que comparten autoridades, evidencias o estados con G-E3. La conclusión es `NONE` respecto de regresión material. No se duplicaron las matrices históricas.

| Cierre previo | Resultado | Contraste focal |
|---|---|---|
| **H01** · Decisiones y permisos | CLOSED DESIGN conservado | R5:54–57,70–75,122–137,336,340,344,378 mantiene directiva y petición distinguibles, decisión por cláusula y aceptación de diseño sin permiso operativo. La nueva autoridad de cierre no recibe un grant de escritura por emitir una disposición. R5:416,422–426 y S2:31–41,69–84. |
| **H02** · Operación parcial | CLOSED DESIGN conservado | R5:148,154–174,380 mantiene el STOP del conjunto afectado. CE-A requiere canal disjunto, grant y guarda propios. CE-B retorna evidencia sin publicación. Una disposición de G-E3 no sustituye la `RECOVERY_DISPOSITION` ni habilita la continuación de una operación parcial. S2:111–119 y S1:199–210. |
| **H03** · Agregación QA | CLOSED DESIGN conservado | R5:238–270,353,356 preserva la competencia del agregador y el acto final de la política congelada. Tres informes sin acto mantienen pendiente el gate. `INTEGRATION_CLOSURE_DISPOSITION` no sustituye a `QA_GATE_AGGREGATE_DISPOSITION` ni a la aceptación de producto. R5:408–412,423 y S1:86–97,218–226. |
| **H04** · Inventario y ZIP | CLOSED DESIGN conservado | R5:274–327,362–367,383 permanece igual al texto correspondiente de R4. Una entrada alterada falla al comparar ruta/blob/hash. Extras dentro de la raíz, symlinks y alias al congelado siguen bloqueados. Se preserva la separación de hashes de insumos y distribución. S1:99–111,131–145,253–257 y Q4 §6.2. |
| **H05** · Corte y versionado | CLOSED DESIGN conservado | R5:196–219,358,361,381,389–398 mantiene actos de adopción por proyecto, pin exacto, migración sin revivir grants y conservación de `UNKNOWN/PARTIAL`. El acto de cierre de integración no cambia pines ni adopta versión, R5:369,413–414. S1:185–197,243–257. |
| **M01** · Procedencia | CLOSED DESIGN conservado | R5:60–64,74,184–194,345–348 distingue actor, función, fuente, predicado y sucesión. La adición de R5:63 enlaza el cierre a un emisor competente y no hace equivalentes identidad, verificación y autoridad. Se conservan los límites históricos de Q4. S3:20–54,117–179. |
| **M02** · Acceso y transferencia | CLOSED DESIGN conservado | R5:221–232,349–352,384 mantiene búsqueda previa, diferencia hash de copia y original, y exige autoridad sobre bytes y destinatario. La función de V requiere acceso al informe y la de P conserva el alcance de publicación autorizado. R5:412,422–426 y S4:21–32,52–65. |

**Inventario.** Se contaron 36 filas VN base y ocho transversales. Los 44 IDs de R5 coinciden en conjunto y orden con R4 y ninguno se repite. `VN-IN-02` es la única fila VN que cambió y conserva su ID. Los 58 controles referidos por R5 se cotejaron en sus tablas fuente: 14 AR-AC + 18 AR-T + 6 AR-N en S2:152–203, 12 A1–A12 en S3:162–177 y ocho SR-T en S4:54–65. Son 58 identidades únicas. El conteo verifica el inventario y no declara una nueva ejecución de esos 102 escenarios.

## 6. Hallazgos, alcance pendiente y retorno

**Hallazgos materiales abiertos: 0.** M03 queda cerrado en diseño. El contraejemplo decisivo de Q4 requiere dos actos y un grant de publicación distinguibles. R5 determina tanto el impedimento de V→P como el caso válido de D facultado. Las precisiones de menor impacto de Q4:76–80 no se promovieron a gates nuevos. El grado de evidencia histórica de S2 queda registrado en §2.2.

La implementación deberá acreditar las asignaciones y delegaciones vigentes, independencia conforme al contrato, cotas del grant, confirmación de expected-head, guarda del medio y readback de las revisiones exactas. Esas comprobaciones pertenecen a sus gates técnicos y de gobierno. IQA-005 acredita la suficiencia de las reglas para especificarlas y evaluarlas.

**Retorno a PCM-002.** Vincular este dictamen con el SHA-256 exacto de R5 y elevar al Owner la decisión de aceptación documental G-C. Cualquier autorización de implementación se tramita por acto o cláusula propia. La conclusión de esta auditoría corresponde al candidato identificado arriba.

```text
CANDIDATE_SHA256: 25e0618857fb42d71a1c74157c9b977d55954feab944c6d9bb409b667ada47ea
M03_DISPOSITION: CLOSED DESIGN
ADVERSARIAL_CASES_REQUIRED: 6
ADVERSARIAL_CASES_DELIVERED: 6
REGRESSIONS_SEVEN_PREVIOUS_CLOSURES: NONE
MATERIAL_FINDINGS_OPEN: 0
IQA_VERDICT: DESIGN PASS
```
