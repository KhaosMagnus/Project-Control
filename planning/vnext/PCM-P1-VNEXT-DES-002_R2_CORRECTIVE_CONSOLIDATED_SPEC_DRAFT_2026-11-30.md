# PROJECT CONTROL MASTER — Especificación consolidada del sucesor portable

**Expediente:** `PCM-P1-VNEXT-DES-002 / R2`  
**Estado:** `CORRECTIVE DESIGN DRAFT / AUTHOR SELF-REVIEW ONLY / NOT INDEPENDENTLY RE-QA-REVIEWED / NOT OWNER-ACCEPTED / NOT IMPLEMENTED`  
**Fecha de corte:** 2026-11-30  
**Alcance de la autorización recibida:** análisis y preparación documental de la Etapa A, sin escrituras GitHub, activación de QA, cambios de permisos, integración, adopción o release.  
**Relación:** sucesor correctivo aditivo de `PCM-P1-VNEXT-DES-001`, SHA-256 `0a51733beb9d949a893f96266314be9687efd5eb14c220e9d467785e89a6b1fd`; responde a `PCM-P1-VNEXT-DES-001-IQA-001`, SHA-256 `6f321baf08bcaa06be9f09447d819337784cb16ceb058955e347e3b371358353`, dictamen `DESIGN REVISE` (5 HIGH, 3 MEDIUM). El original y la QA no se alteran. El archivo R2 no hereda ni un PASS previo ni autorización de publicación.  
**Importante:** las palabras MUST/SHOULD de este borrador describen **requisitos candidatos**, no una norma ya vigente.

## 0. Resultado ejecutivo y límites

Se propone un sucesor del protocolo/Bootstrap v1.0 que incorpore **seis mejoras** sin crear una infraestructura adicional ni imponer una tecnología de almacenamiento nueva. La presente revisión corrige el diseño según IQA-001, pero **no constituye QA independiente, aceptación ni autorización para implementarse**.

Las prioridades son: (1) solicitudes comprensibles y concedibles por operación; (2) procedencia y atribución por afirmación; (3) reconciliación de registros con evidencia posterior; (4) descubrimiento documental antes de declarar ausencia; (5) versionado según compatibilidad; (6) empaquetado determinista desde el repositorio maestro.

**No se pretende** resolver aquí el histórico G2-B, validar idempotencia/CAS real, crear un sistema de permisos, exigir una base de datos central, reconstruir íntegramente PCM-001 ni publicar evidencia privada en repositorio público. Esos asuntos mantienen su expediente y efecto sobre gates futuros.

## 1. Fuentes congeladas y precedencia

### 1.1 Estado de GitHub inspeccionado

| Rama | Commit exacto inspeccionado | Uso |
|---|---|---|
| `main` | `6d6f3639bc0cb84bc76845ad66f859e3fa1117bb` | producto aún sin release portable incorporada |
| `dev/portable` | `e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6` | snapshot histórico v1.0; futura rama de trabajo |
| `meta/project-control` | `c5f23b9b1533e616a1593d2b74ae35beb696f026` | fuente documental local e índices; no se fusiona con producto |

Estos son **pines de análisis**, no supuestos de HEAD perpetuo. Cualquier operación futura debe volver a leer refs antes de actuar.

### 1.2 Contratos y evidencias de diseño

| Fuente | Git blob SHA | Autoridad efectiva / límite |
|---|---|---|
| `bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/protocol/GENERIC_PROJECT_CONTROL_PROTOCOL-v1.0.md` (`dev/portable`) | `1ac3689c1e811d1594291afee6b2c1c6efd093d0` | baseline FROZEN, no modificable |
| `planning/PCM-GOV-AUTHREQ-DES-002_R2_AUTHORIZATION_GATE_CORRECTIVE_CANDIDATE_2026-11-22.md` (`meta`) | `3e817012a1207eec3fe20a058333724b13b20506` | R2 con dos QA de diseño `DESIGN PASS (CONDITIONAL)` externas; no adoptado como estándar |
| `records/provenance/PCM-GOV-PROV-DES-003_ATTRIBUTION_CONTRACT_R3_CORRECTIVE_DRAFT_2026-11-20.md` (`meta`) | `9ed659715a47a199df4b21005382c68678958dc8` | política aceptada solo local/prospectivamente mediante constancia separada |
| `records/provenance/PCM-GOV-PROV-R3-ACCEPTANCE-001_LOCAL_OWNER_DECISION_RECORD_2026-11-21.md` (`meta`) | `107aab1f7332849385737655bb171da1b712980a` | constancia del acto, secundaria para auditor sin turno Owner original |
| `planning/PCM-GOV-RECOVERY-SOURCE-001_PROJECT_LIBRARY_DISCOVERY_CONTROL_2026-11-22.md` (`meta`) | `3b83f096e4d5f2f534db116239fae6bdc76902b2` | guía local autorizada; no norma portable |
| `proposals/PCM-VERSIONING-001_SEMVER_POLICY_PROPOSAL_2026-11-22.md` (`meta`) | `c03dee5fad56a09113741b0cda33065fff374221` | propuesta SemVer, no aceptada |
| `planning/PCM-P1-PREP-001_PORTABLE_BOOTSTRAP_EXTRACTION_READINESS_2026-11-22.md` (`meta`) | `14e2afa2ce8e3d7ecf6fcf14dd87870294c2aafa` | diagnóstico de importación y builder histórico |
| `bootstrap/legacy/build_package_yu3doh_v1.py` (`dev/portable`) | `83a580f9d2339e566ea2a2ceddfa98b39f9ef07f` | artefacto histórico; referencia no ejecutable como builder maestro actual |

**Informes de QA R2 disponibles en archivos del Proyecto:** `PCM-GOV-AUTHREQ-DES-002_IQA-002_CHATGPT_REPORT.md`, `PCM-GOV-AUTHREQ-DES-002_IQA-002_GROK_REPORT.md`, y anexo complementario de Grok. ChatGPT verificó 14/14 AR-AC y 24/24 escenarios documentales; Grok completó 14 criterios y los escenarios mediante informe+anexo. F1/F2/F3 cerrados **solo en diseño**. Los originales no quedan incorporados automáticamente al repositorio público.

**Regla de precedencia del borrador:** contratos y decisiones históricas siguen vigentes únicamente dentro de su alcance. Este documento no altera sus bytes. Si el diseño nuevo contradice un contrato vigente, se identifica la incompatibilidad y se detiene su adopción hasta disposición competente.

## 2. Modelo funcional e identidades: una única fuente lógica de eventos

El sucesor no impone YAML, SQL, carpetas ni un servicio permanente. Sus campos pueden representarse en documentos versionados, un ledger o equivalente. **Las identidades y relaciones sí son obligatorias.** El ledger/índice es una proyección reconstruible de hechos, no sustituto de actos verificables.

| Objeto | Identidad y cardinalidad | Invariante |
|---|---|---|
| `Requirement` | `requirement_id`; cero o más peticiones por requisito | Todo requisito material reconocido conserva estado, procedencia y autoridad de disposición, aunque no exista solicitud ejecutiva todavía |
| `Request` | `request_id`; 0..N por requisito; 0 permitido para directiva Owner | `PREPARED_NOT_REQUESTED` != `REQUEST_EMITTED_PENDING`; fecha, destinatario y fuente de emisión acreditadas |
| `Decision` | `decision_id`; 1..N cláusulas | Acto efectivamente emitido por autoridad competente; proyecto, versión de control y alcance efectivo |
| `DecisionClause` | `clause_id`, `decision_id`, `outcome`, `modified_text`, exclusiones | Una decisión mixta no se resume en `GRANTED` global; `REJECT`, `DEFER`, `REVISE`, `ACCEPT`, `ACCEPT_MODIFIED` son eventos distinguibles |
| `Grant` | `grant_id` referido a una o varias cláusulas de efecto concedido | Tipo `ONE_SHOT` o `REUSABLE_WITHIN_SCOPE`, vigencia, condiciones, actor/delegación, operaciones permitidas, exclusiones y evidencia de autoridad restante; aceptación de diseño no genera grant operativo |
| `Operation` | `operation_id` estable; exactamente un alcance lógico definido por grant/cláusula | Una operación referencia grant efectivo y objetos/precondiciones; `operation_id` **no** acredita idempotencia técnica |
| `Attempt` | `attempt_id` único; 0..N por operación | Distinto del ID de operación; fase, respuesta de herramienta, efecto observado, hora y evidencia de cada intento |
| `EvidenceSource` | `evidence_id`/revisión/locator/bytes o limitación | Distinguir original, copia exacta, fragmento, resumen o metadatos; custodio y clasificación |
| `Claim` | `claim_id`, predicado, fuente, grado, alcance | Atribuir `PRIMARY_OBSERVED`, `SECONDARY_ATTRIBUTED`, `INFERRED_WITH_BASIS`, `UNKNOWN` **por afirmación** |
| `Verification` | `verification_id`, `operation_id`, `attempt_id?`, revisiones antes/después | Readback de efecto completo/parcial/ausente/desconocido; identidad de delta y limitaciones |
| `Disposition` | `disposition_id`, actor autorizado, competencia, vigencia, sucesión | Un análisis recomienda; la decisión efectiva modifica el estado autoritativo mediante escritura autorizada, no reescribe registros congelados |
| `QAReview` | `qa_id`, gate, candidato, revisión, contrato y evaluador | Resultado y suficiencia aplicables solo al objeto/caso realmente evaluado, con condiciones independientes de Owner acceptance/integration |

El dato puede vivir en un mismo registro físico. Las referencias pueden ser IDs directos o relaciones verificables equivalentes. **No crear un nuevo backend por esta especificación.**

### 2.1 Reglas de enlace y precedencia

1. Un `Request` emitido enlaza requisito y actor destinatario; una directiva Owner directa enlaza `Decision` al requisito sin inventar Request.
2. Cada cláusula de decisión tiene `source_id`, resultado, cobertura material, efecto de ejecución (`true/false/unknown`) y alcance autorizado. Una cláusula `REJECT` terminal no se reabre por temporizador ni inferencia. Si el Owner modifica B por B′, registrar B′ y su autor del delta.
3. Un `Grant` refiere únicamente las cláusulas que conceden **efecto operativo**; una misma cláusula puede cubrir varias operaciones solo con alcance y política expresamente suficientes. No trasladar un one-shot a otro efecto.
4. Cada `Attempt` se vincula a una `Operation`; la misma operación persiste tras `UNKNOWN`, `PARTIAL`, `CONFIRMED_NOT_APPLIED`, `CONFIRMED_APPLIED` y relevo, hasta reconciliación/cierre válido.
5. `EvidenceSource` acredita disponibilidad e identidad de fuente; cada `Claim` acredita qué se afirma y en qué grado. No elevar un acto del Owner a primaria porque esté narrado en un documento primario.
6. Estado de solicitud, decisión, grant, operación, QA, aceptación, integración, release y adopción **son dominios separados**. Un estado posterior no muta retroactivamente el anterior.
7. Ante contradicción material entre norma en vigor, decisión y fuente secundaria: preservar los originales, STOP del efecto afectado y remitir disposición a autoridad competente. El borrador sucesor no sustituye el protocolo pinneado del adoptante.

## 3. IMP-01 — Gate de autorización completo, explícito y ejecutable

### 3.1 Reglas candidatas

- `PC-AR-01`: `RECOMMENDATION` no es `AUTHORIZATION_REQUEST`; una solicitud no concede permiso; un `DESIGN PASS` no concede escritura, integración ni release.
- `PC-AR-02`: **cuando el asistente trate una acción material como necesaria y todavía no autorizada, DEBE emitir una solicitud visible, completa e identificable al competente, o declarar `BLOCKED_AUTHORITY` formulando una aclaración concreta** si falta autoridad/objeto indispensable. `PREPARED_NOT_REQUESTED`, `PROPOSED` o una sugerencia de hacerlo después no son cierres válidos de esa acción. La asesoría puramente incidental sin acción material necesaria es `OUT_OF_SCOPE_NO_ACTION`; no se fabrica gate.
- `PC-AR-03`: una ficha autocontenida muestra qué acto se pide, qué objetos modifica, quién ejecutará, restricciones, STOP, evidencia y qué ocurre si no se aprueba. Mostrarla **no** equivale a emisión del Owner.
- `PC-AR-04`: una instrucción directa competente, auténtica, clara y materialmente suficiente puede conceder alcance sin solicitud previa. Registrarla como decisión directa sin inventar Request. Si falta un dato que altere el efecto, STOP de ese efecto y petición de precisión; continuar análisis seguro dentro del mandato.
- `PC-AR-05`: `DEFERRED_BY_AUTHORITY` requiere acto, fuente, motivo y condición de reapertura; `REJECTED_BY_AUTHORITY` requiere rechazo competente y no se transforma en DEFER, REVISE o NONE. Botones/listas sugeridos no limitan decisiones del Owner.
- `PC-AR-06`: una concesión tiene modo, vigencia, objeto, alcance, cláusula autorizante, delegación, estado e intentos. Un `ONE_SHOT` no se convierte en autorización permanente. Se separan respuesta de herramienta, efecto observado y autoridad restante.
- `PC-AR-07`: operación lógica e intentos se preservan; `UNKNOWN` y `PARTIAL` no permiten reintento ciego. `CONFIRMED_APPLIED` prohíbe duplicar el efecto. `CONFIRMED_NOT_APPLIED` no concede por sí solo permiso de nueva escritura.
- `PC-AR-08`: decisión mixta con A, B′ y C = tres disposiciones ligadas a fuente común; B′ recoge el delta y su emisor; la aceptación de contenido no se confunde con `execution_authorized=true`.
- `PC-AR-09`: terminar materialmente exige readback aplicable de identidad, delta, árbol/objeto y refs protegidas; publicar no implica QA, Owner acceptance, release ni adopción.
- `PC-AR-10`: ante ref autoritativa, el adaptador exige actualización **atómica condicionada** por revisión previa/ausencia esperada, o mecanismo equivalente realmente verificado, más conservación de historia. Una lectura previa, `force=false`, `operation_id` o expected SHA en una instrucción no prueban por sí solos enforcement del backend. **Si la capacidad no puede acreditarse: BLOCKED_ADAPTER / NO WRITE.**
- `PC-AR-11`: el grant y las condiciones de recuperación se transportan entre instancias; relevo o cambio de chat no refresca permisos.
- `PC-AR-12`: para cada ejecución distinguir acuse, efecto verificado, suficiencia de readback y autorización restante; no afirmar consumo ni disponibilidad a partir de un error solo.

### 3.2 Solicitud visible al Owner: once campos y requisitos por clase

| Campo | Dato mínimo para una solicitud ejecutiva | Cuándo puede ser `N/A` |
|---|---|---|
| 1. ID, gate y autoridad | `request_id`, decisor competente y referencia de delegación | Nunca si se pide una decisión reservada |
| 2. Acción/propósito | verbo, razón concreta, efecto y cláusulas que se decidirán | Nunca en acción material |
| 3. Operador | actor designado o designación por acto separado claramente anterior a ejecución | Solo en autorización **exclusivamente de diseño** sin operación |
| 4. Objetos/destino | repositorio/store, rama/ref, rutas/unidades afectadas, artefacto y resultado esperado según adaptador | Solo si el efecto no afecta un objeto externo identificable; justificar |
| 5. Estado inicial | versión de control, producto/revisión y HEAD o ausencia comprobada si rige; condiciones observables | Si no hay store ni estado que condicione el efecto; justificar |
| 6. Operaciones permitidas | conjunto cerrado de efectos, modo one-shot/reusable, vigencia, secuencia y reintentos cubiertos | Nunca para acción ejecutable |
| 7. Exclusiones | no-permisos expresos, incluso otras ramas/gates/proyectos | Nunca para acción con posibles escaladas; `NONE` solo justificado |
| 8. Efecto esperado | identidad del delta, cambios permitidos, estado de llegada y criterio de parcialidad | Nunca para ejecución |
| 9. STOP/recuperación | conflictos, ref cambiada, `UNKNOWN`, `PARTIAL`, permiso vencido, integridad, ruta de escalamiento | Nunca para escritura o acto no reversible |
| 10. Evidencia de término | qué readback demuestra cumplimiento, por quién, identidad antes/después y custodia | En tarea de diseño, informe de diseño como salida |
| 11. Alternativa de no actuar | estado pendiente y destinatario/condición de reanudación | No omitir: puede ser `NO_ACTION_REQUIRED` argumentado |

- **Clase `DESIGN_ONLY`:** objeto candidato, fuentes, entregable y exclusiones; no requiere HEAD de producto si no habrá escritura. Indicar `execution_authorized=false`.
- **Clase `DOCUMENTARY_PUBLICATION`:** archivos/rutas exactos, permisos/publicabilidad, expected-head y mecanismo condicional, bytes autorizados, readback. Si el decisor aprueba solo preparación, no se publica.
- **Clase `GIT_WRITE` / `PERMISSION_CHANGE` / `INTEGRATION` / `RELEASE`:** precondiciones, actor y delegación, objetos/ref exactos, guard real, tipo de efecto, método, fallo parcial, límites, controles y evidencias obligatorias. Si falta uno esencial, `INCOMPLETE_REQUEST / BLOCKED_AUTHORITY`, no ofrecer un `GRANTED` ejecutable.
- **Clase `QA_ONLY`:** candidato exacto, contrato de aceptación, independencia exigida, fuentes, dictamen/retorno, no escritura ni autoridad de aceptación Owner.
- Si el Owner envía una orden directa, no se exige retroinventar once campos en un mensaje inexistente, pero **el ejecutor debe verificar que el acto efectivo cubre los campos materiales de su clase**. Las lagunas sustantivas bloquean el efecto.

### 3.3 Máquina de estados de solicitud, decisión y trabajo (dominios separados)

| Acto constatado | Estado de solicitud | Cierre de trabajo permitido | Efecto de ejecución |
|---|---|---|---|
| Consejo incidental sin acción material necesaria | `NOT_APPLICABLE` | `OUT_OF_SCOPE_NO_ACTION` | Ninguno |
| Documento/solicitud solo preparado por agente | `PREPARED_NOT_REQUESTED` | `PREPARED / ACTION_PENDING`, **no cierre** de acción necesaria | Ninguno |
| Solicitud realmente emitida, sin respuesta | `REQUEST_EMITTED_PENDING` | `REQUEST_EMITTED_PENDING` | Ninguno |
| Owner aprueba solo contenido/diseño | `DECIDED_ACCEPTED_DESIGN_ONLY` | `DESIGN_ACCEPTED` sujeto a alcance | No concede escritura |
| Owner concede efecto delimitado | `DECIDED_GRANTED` o `GRANTED_MODIFIED` | `AUTHORIZED_IN_SCOPE` mientras cumpla condiciones | Solo efectos enumerados |
| Owner rechaza cláusula | `DECIDED_REJECTED` | `REJECTED_BY_AUTHORITY` | Prohibido para esa cláusula |
| Owner aplaza cláusula | `DECIDED_DEFERRED` | `DEFERRED_BY_AUTHORITY` con reapertura | Sin ejecución hasta reactivación válida |
| Owner pide revisar | `DECIDED_REVISE` | `REVISE_REQUIRED` | Solo trabajo previo autorizado, no nuevo permiso |
| Autoridad u objeto incierto | `UNKNOWN` o `BLOCKED_AUTHORITY` | `BLOCKED_AUTHORITY` con pregunta material | STOP del efecto |
| Efecto validado por readback | estado de decisión permanece | `VERIFIED_COMPLETE` para la operación exacta | No implica aceptación de otros gates |

`REJECT` puede emitirse aunque un UI ofrezca solo `GRANTED / DEFERRED / REVISE`. Un rechazo no se reabre automáticamente. Una modificación parcial se modela por cláusula, con nueva versión de B′ en la decisión efectiva y su fuente.

### 3.4 Transición de grants, intentos y verificación

| Resultado acreditado | Efecto y autoridad restante | Única acción material permitida sin grant nuevo |
|---|---|---|
| `PREPARED`, aún sin intento | `AVAILABLE` solo si grant vigente, alcance y precondiciones acreditadas | Ejecutar operación autorizada una vez por procedimiento vigente |
| `SUBMITTED` con herramienta `FAILURE` o timeout, efecto no demostrado | `UNKNOWN`; no inferir aplicación ni consumo | Solo lecturas de reconciliación permitidas; STOP escritura |
| `UNKNOWN` tras readback insuficiente | `UNKNOWN` / `EXECUTION_UNCERTAIN` | Repetir únicamente verificación permitida; no retry de efecto |
| `CONFIRMED_APPLIED` de efecto completo e idéntico | `CONSUMED` para one-shot relativo al efecto; operación completada | No duplicar escritura; nuevas acciones requieren autorización aplicable nueva |
| `CONFIRMED_NOT_APPLIED` con lectura concluyente | `AVAILABLE/CONDITIONAL` únicamente si el mismo grant sigue vigente, cubre **el mismo intento lógico** y reintento, actor y precondiciones coinciden | Nuevo `attempt_id` bajo **mismo** `operation_id`, solo si el guard atómico efectivo sigue acreditado |
| `PARTIAL` o diferencia de delta/objeto | `CONDITIONAL/UNKNOWN`, no afirmar consumo íntegro | STOP efectos nuevos; documentar delta y pedir disposición competente cuando cambia alcance, orden, riesgo o recuperabilidad |
| Resultado confirmado pero backend no demuestra atomicidad/guard requerido | bloqueo técnico, aunque el grant histórico exista | No escribir sobre refs autoritativas; diseñar/probar guard por gate separado |
| Relevo de chat o cambio de protocolo | Preservar grant/cláusula/ID/efecto/estado y fuente | Solo después de reconstruir y verificar competencia y guard vigentes |

**Estado mínimo durable por operación:** `grant_id`, `issuer`, `source_grade`, `decision_id`, `clause_id`, `granted_scope`, `excluded_scope`, `grant_mode`, vigencia, operador/delegación, `operation_id`, `before_revision`, `attempts[attempt_id,phase,tool_result,observed_effect,evidence]`, `last_confirmed_effect`, `remaining_authority`, `recovery_action` y límites. El readback conserva commit antes/después, árbol/delta, blobs/paths y refs protegidas si aplica. El estado `operation_id` es correlación, no idempotencia automática.

### 3.5 Regresiones vinculantes de diseño (no pruebas ejecutadas)

Conservar **sin reescribir** el candidato de autorizaciones R2 y sus 14 AR-AC, 18 AR-T, 6 AR-N. Incorporar en el sucesor la precisión editorial de `AR-N02`: borrador no emitido = `AGENT_DRAFT/PREPARED_NOT_REQUESTED`; `PENDING_OWNER_DECISION` solo tras solicitud realmente emitida. Los dos dictámenes independientes R2 están disponibles para coordinación, pero **no se importan sus resultados como PASS del sucesor**.

### 3.6 Ejemplo acotado, sin petición real

`PCM-EXAMPLE-001`: Solicitud **preparada** para agregar exactamente `templates/AUTHORIZATION_REQUEST.md` al candidato futuro: `request_id=EXAMPLE-001`, `issuer=AGENT_DRAFT`, `owner_decision=NONE`, `operator=PROPOSED_ONLY`, `execution_authorized=false`, `grant_mode=NONE`, `before_revision=TO_BE_OBSERVED`, `STOP=NO_WRITE_UNTIL_GRANT`, `effect=one file proposed`. **No es `REQUEST_EMITTED_PENDING` ni permite cambios.** Si no se pide esa operación material en el flujo real, ningún request es necesario.

## 4. IMP-02 — Procedencia y atribución atómica

- `PC-PV-01`: campos semánticos `idea_originator`, `recommender`, `drafter`, `issuer`, `decision_maker`, `authorizer_of_execution`, `operator`, `effect_verifier`, `qa_reviewer`, `error_source`, `disposition_authority`, cada uno en los actos donde aplique. No atribuir al Owner la idea solo porque adopte una propuesta.
- `PC-PV-02`: distinguir **humano**, cuenta técnica, agente/instancia y función o rol; la misma persona puede operar dos cuentas, y dos modelos/chats no prueban independencia humana.
- `PC-PV-03`: gradación por `claim_id` y predicado, con `source_id`, localizador, revisión, grado y limitación; una fuente original es primaria de su texto y puede ser secundaria del acto que relata.
- `PC-PV-04`: texto redactado por el agente y emitido después por Owner: `drafter=AGENT`, `issuer=OWNER` solo ante el acto observado. Decisión mixta A/B′/C conserva fuente del mensaje y atribuye la edición B′ a quien formuló ese cambio.
- `PC-PV-05`: la **orden propia del Owner** se distingue de una decisión directa sobre tema recomendado por agente. Si no está probado quién originó inicialmente la idea, `idea_originator=UNKNOWN`; un mensaje original Owner puede acreditar la emisión sin probar autoría absoluta.
- `PC-PV-06`: `PROVENANCE_CORRECTION` incluye `old_claim`, `corrected_claim`, `reason`, `evidence_refs`, `author_of_correction`, `disposition_authority`, `owner_or_delegate_decision_id`, `effective_from`, `supersedes_ref`; no altera bytes ni QA históricas. Hasta la disposición competente, la corrección sigue `PROPOSED`.
- `PC-PV-07`: conservar en incidentes la secuencia recomendación defectuosa → decisión → operador → efecto → readback/verificador → disposición; separar la responsabilidad técnica observada de inferencias de intención o culpa.

**Alcance:** R3 fue aceptado para **gobierno documental local**, no como protocolo portable. Los ejemplos P5→P6 y su enmienda son evidencia/historia de aquel proyecto, **no reglas universales** ni aceptación retroactiva. Las doce pruebas A1–A12 continúan como regresión documental; en los casos basados en mensajes no accesibles, clasificar `INCONCLUSIVE` en cuanto al hecho histórico y usar casos sintéticos para evaluar el contrato abstracto.

## 5. IMP-03 — Versionado, compatibilidad y migración

- `PC-VR-01`: cada sucesor especifica versión, manifiesto exacto, política de compatibilidad, migración, cambios, QA, registro de adopción y recuperación; no edita v1.0.
- `PC-VR-02`: bajo **SemVer solo si Owner la adopta**, `MAJOR` es ruptura de contrato obligatorio; `MINOR` capacidad compatible; `PATCH` corrección compatible. **La existencia de un migrador no convierte una ruptura obligatoria en MINOR**; puede reducir su costo, no su clasificación.
- `PC-VR-03`: conservar nombre/bytes/digest del v1.0. No renombrar retroactivamente `v1.0` como `v1.0.0`.
- `PC-VR-04`: un release del maestro no cambia el pin de ningún adoptante; adopción/rollback requieren decisión propia, exacta y registro efectivo.
- `PC-VR-05`: una ficha nueva obligatoria que invalida operaciones antes admisibles es **presuntivamente incompatible (MAJOR)** bajo la SemVer propuesta, aunque se toleren lectores antiguos. Para considerar MINOR, probar equivalencia de workflows reales y que ninguna nueva precondición obligatoria rompe contratos válidos previos. La etiqueta queda `TBD_OWNER_AFTER_COMPATIBILITY_QA`.
- `PC-VR-06`: la adopción del sucesor no reinterpreta autorizaciones ni QA previas, ni amplía grants de una revisión anterior. Los expedientes activos requieren reglas explícitas de transición.

### 5.1 Contrato mínimo de corte de adopción

1. Registrar `project_id`, versión pin anterior y revisión exacta de control, versión sucesora candidata, actor/Owner y decisión de adopción efectiva, timestamp, revisión de adopción y estrategia de retorno/rollback.
2. Inventariar requisitos abiertos, peticiones emitidas, decisiones mixtas, grants disponibles/consumidos/inciertos, operaciones e intentos `UNKNOWN/PARTIAL`, QA de revisiones anteriores, integraciones pendientes y delegaciones/roles. **No inventar campos históricos ni migrar `UNKNOWN` a `AVAILABLE`.**
3. Registrar equivalencias semánticas por objeto/estado y qué contrato gobierna la continuación de cada expediente. Si la actuación bajo versión nueva exige un requisito no acreditado, bloquear el efecto hasta decisión competente; las lecturas autorizadas de reconciliación pueden continuar.
4. Una operación activa conserva `operation_id`, fuente de grant, cláusulas, intentos y efecto observado tras el corte; **no** se recrea como operación nueva. Un grant de versión anterior solo cubre lo que concedió, sujeto al contrato aplicable y a la decisión de transición.
5. Preservar inmutable el texto original y añadir evento de adopción/sucesión. No convertir QA antigua en aceptación nueva; revisión y contrato de QA siguen pinneados.
6. Para revertir el pin, exigir disposición Owner, compatibilidad, conservación de operaciones ya aplicadas y lectura del estado actual; no reabrir grants consumidos.

### 5.2 Perfiles mínimos de prueba de migración

- Adoptante nuevo sin historia de producto ni operaciones: `NOT ESTABLISHED/NONE` legítimos; adopción con pin real.
- Adoptante v1.0 sin expedientes activos: se conserva historia y se registra migración sin mutar registros pasados.
- Adoptante v1.0 con Request abierta y grant `ONE_SHOT` con intento `UNKNOWN`: bloqueo de escritura tras migrar, mismo ID, búsqueda de readback, no duplicación ni nueva delegación implícita.
- Adaptador distinto de Git/Markdown: demostrar las semánticas de identidad, evidencia durable y actualización condicional **equivalentes** o marcar efectos incompatibles como bloqueados.

## 6. IMP-04 — Recuperación documental sin autoridad implícita

- `PC-SR-01`: identificar nombre literal, alias, revisión, fuente esperada y propósito. Buscar en superficies **pertinentes y accesibles**: conversación/Project/Biblioteca, Spaces si disponible, conectores autorizados y repo/commit si aplica. No afirmar universalidad de acceso.
- `PC-SR-02`: resultados `DIRECT_BYTES`, `INDEXED_TEXT`, `METADATA_ONLY`, `UNAVAILABLE`. Solo declarar hash calculado si se accede a bytes originales; hash mostrado en metadatos no prueba recálculo.
- `PC-SR-03`: abrir la versión pertinente cuando el objetivo requiere examen de contenido. Diferenciar original, copia exacta con hash coincidente, traducción/proyección, resumen y extracto. Un resumen no reemplaza el original.
- `PC-SR-04`: homónimos se desambiguarán con localizador, versión, origen, contenido y hash cuando proceda; ante versiones incompatibles no seleccionar silenciosamente una.
- `PC-SR-05`: para estado GitHub distinguir revisión pinneada (snapshot) y HEAD observado actual. Aplicar precedencia por ámbito/competencia, no por nombre más reciente.
- `PC-SR-06`: privacidad: `PUBLICABLE` permite publicar solo dentro del propósito y autorización efectiva; `SANITIZABLE` exige revisar y aprobar los bytes saneados para destino; `CONFIDENTIAL` o `UNCLASSIFIED` **no se publican** hasta disposición competente. Un grant de trabajo genérico no autoriza exposición pública ni transferencia entre cuentas/proveedores.
- `PC-SR-07`: evitar duplicación si un documento verificado puede referenciarse; materialización para procesar no cambia custodia. Citar identidad y accesibilidad efectiva.
- `PC-SR-08`: si no se localiza, `NOT_LOCATED_IN_ACCESSIBLE_SOURCES` con superficies consultadas. No declarar `DOES_NOT_EXIST` ni pedir al Owner que recargue un archivo hasta completar búsqueda pertinente.

Los ocho casos históricos `SR-T01–SR-T08` siguen siendo regresión; los artefactos sensibles permanecen fuera del payload del producto salvo autorización propia.

## 7. IMP-05 — Reconciliación de ledger, evidencia y autoridad

### 7.1 Detección y clasificación sin saltos de gate

Una fuente identificada puede cambiar la evaluación de **un hecho**, no necesariamente del gate. Separar `REPORTS_LOCATED` (archivos hallados), `REPORTS_APPLICABLE` (misma revisión/contrato/gate) y `QA_GATE_SATISFIED` (competencia y condiciones acreditadas). Estos hitos requieren verificación **individual**, no equivalencia automática.

Por cada comparación documentar `case_id`, `gate_id`, `candidate_revision/hash`, `contract_revision`, `source/claim`, fecha y precedencia, evaluador designado e independencia requerida, tipo de QA, método, veredicto, condiciones satisfechas/pendientes, autoridad de disposición, estado anterior del ledger, delta propuesto y restricciones de publicación. QA documentaria no sustituye QA técnica si el contrato exige ambas.

Resultados analíticos no exclusivos (registrar uno o varios con ámbito):

| Estado | Condición de uso |
|---|---|
| `CONSISTENT` | índice y fuentes aplicables no muestran diferencia |
| `REPORTS_LOCATED / APPLICABILITY_PENDING` | informes accesibles, pero alcance, competencia, revisión, identidad o condiciones todavía no cotejados |
| `STALE_RECORD` | **acto/fuente competente posterior y aplicable** demuestra que índice sigue en un estado anterior; identificar exactamente qué campo |
| `MISSING_EVIDENCE` | no existe prueba suficiente accesible para una conclusión concreta |
| `UNRESOLVED_AUTHORITY` | no se acredita quién podía dictaminar/disponer o el alcance efectivo |
| `CONTRADICTORY_SOURCES` | dos fuentes **comparables, vigentes** y de autoridad relevante se contradicen materialmente; STOP del gate afectado |
| `OUT_OF_SCOPE` | afirmación no pertenece al gate o revisión evaluados |

### 7.2 Facultades de actualización y ejemplos

- Un **evaluador QA designado** determina suficiencia según contrato congelado y su objeto exacto; el reconciliante documental puede verificar que el dictamen existe y es aplicable, sin fingirse QA independiente.
- El coordinador identifica la propuesta, la fuente y los campos afectados; actualiza ledger/índice **solo dentro de autoridad de publicación vigente**. La decisión de aceptación Owner, integración, release, excepción o nueva QA pertenece a su gate competente.
- Las decisiones y resultados congelados permanecen intactos; una corrección posterior es aditiva y enlazada. Ante discrepancia material pendiente, STOP del efecto dependiente, no del análisis permitido.
- **Ejemplo condicional, no afirmación automática de gate satisfecho:** si el índice dice `QA PENDING` y aparecen dos informes `PASS`, primero registrar `REPORTS_LOCATED`. Cotejar mismo candidato exacto, QA solicitada, evaluadores, independencia exigida y condiciones. **Solo si** todo resulta aplicable, señalar `STALE_RECORD / QA REVIEW COMPLETED`, proponer delta de ledger e indicar Owner acceptance pendiente; si no, conservar `APPLICABILITY_PENDING`, `MISSING_EVIDENCE` o `UNRESOLVED_AUTHORITY` según causa. **Nunca:** `OWNER ACCEPTED` por inferencia.

**Caso R2 histórico:** el ledger de `meta@c5f23...` refleja el corte anterior a los informes de la revisión R2; en la presente coordinación existen los dos originales y anexo. Esta observación no reemplaza contrastar identidad/QA/alcance, y la cuenta alterna no tuvo acceso a esos archivos. Por tanto `REPORTS_LOCATED / APPLICABILITY_REVIEW_REQUIRED` es una conclusión segura hasta cerrar esa comparación; no usar el ejemplo como prueba independiente de `STALE_RECORD`.

## 8. IMP-06 — Contrato reproducible de builder/distribución

### 8.1 Límite de la herramienta y fuente canónica

- `PC-BD-01`: entrada = **inventario aprobado y revisión Git exacta** del propio `Project-Control`, leída mediante snapshot exportado del commit o checkout limpio cuyo conjunto de bytes se coteje contra el pin. Un worktree con cambios/staged/untracked en la zona de entrada queda `STOP`; no leer extras. No requerir objeto Git histórico de YU3DOH ni acceso de red.
- `PC-BD-02`: **rechazar todos los symlinks**, incluidos declarados, en archivos y componentes intermedios. Rechazar rutas absolutas, `..`, traversal, separadores ambiguos, rutas que salgan de la raíz tras resolverla, entradas duplicadas, colisiones de case/normalización en plataformas soportadas, dispositivos, sockets y componentes no regulares; no seguir redirecciones inesperadas. Validar fuente y destino antes de abrir o escribir.
- `PC-BD-03`: la lista canónica de payload es una lista **cerrada de archivos regulares** con rutas relativas POSIX exactas. Los `tools/`, `tests/` y artefactos de la rama de desarrollo se excluyen por definición del ZIP. `ARTIFACT_INDEX` puede ser parte de `REQUEST_LEDGER` si satisface la semántica; ningún archivo opcional aparece por accidente.
- `PC-BD-04`: copia canónica del protocolo en payload. Si la fuente incluye otra copia canónica, cotejar identidad de bytes y abortar discrepancia; conservar pin y digest del v1.0 en expediente separado.

### 8.2 Perfil de ZIP de referencia para el sucesor (candidato; futuro pin de versión)

| Aspecto | Valor propuesto verificable |
|---|---|
| Estructura | raíz de ZIP `PROJECT_CONTROL_BOOTSTRAP-<OWNER_APPROVED_VERSION>/`, entradas ordenadas por nombres relativos POSIX UTF-8 |
| Payload base | 14 archivos nombrados exactamente en §9, más `MANIFEST.sha256` (15 miembros ZIP) |
| Archivo ordinario | `ZIP_STORED` sin compresión, timestamp fijo `(1980,1,1,0,0,0)`, Unix regular `0644`, sin comentarios ni extra fields |
| Manifiesto | UTF-8; una línea `SHA256  relative/path` por cada payload salvo el manifiesto, orden lexicográfico, `\n` final, sin archivo extra ni doble entrada |
| Integridad externa | SHA-256 de ZIP completo en sidecar fuera del ZIP, con nombre/version aprobado; **anclaje aprobado** a revisión/candidato y manifest, no un hash huérfano |
| Toolchain | versión/runtime y procedimiento determinista registrados; no afirmar identidad interplataforma sin prueba independiente |
| Outputs | directorio temporal/nuevo y destino final **separados** de `v1.0`; impedir alias, sobreescritura o escritura a rutas congeladas |
| Failures | error en identidad, archivo faltante/extra, ruta/colisión, manifest, ZIP/CRC/digest, bytes o destino => `FAIL/STOP`, sin release/publicación de distribución |

Validar antes de publicar: conjunto de miembros exacto, CRC, bytes por miembro, SHA de manifiesto y archivos, digest externo y referencia/pin de fuente. Dos builds independientes desde mismo pin/toolchain en destinos distintos deberán entregar bytes/digest iguales en la etapa técnica autorizada; no se realiza aquí.

### 8.3 Perfil de fallos seguros

El constructor produce primero en ubicación nueva aislada, verifica, y únicamente después considera promoción autorizada del artefacto. En cualquier fallo: borrar/aislar solo salida temporal propia dentro de la política autorizada, conservar fuente y ZIP v1.0 sin mutación, no etiquetar candidato PASS, devolver evidencia de causa. No usar flags de force ni permisos administrativos para evadir guardias. La ruta histórica `bootstrap/legacy/build_package_yu3doh_v1.py` queda documentalmente conservada y **no es** herramienta válida de distribución maestra.

## 9. Mapa de artefactos del sucesor — diseño, no rutas publicadas

`dev/portable` es entorno de desarrollo previsto; `main` no se toca. El nombre `vNEXT` sigue siendo **marcador de diseño**, no versión ni permiso de publicación. En la implementación futura, reemplazar `<OWNER_APPROVED_VERSION>` tras decisión competente, sin sobrescribir `bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/`.

**Inventario cerrado propuesto de 14 archivos de payload, más manifest (15 miembros ZIP):**

| # | Ruta relativa dentro del ZIP | Función |
|---|---|---|
| 1 | `START_HERE.md` | Bootstrap, adopción, límites, gates |
| 2 | `PACKAGE_METADATA.md` | Versión, artefacto y procedencia |
| 3 | `protocol/GENERIC_PROJECT_CONTROL_PROTOCOL.md` | Protocolo sucesor normativo una vez aceptado/released; v1.0 permanece aparte |
| 4 | `adapters/GITHUB_DEFAULT.md` | Capacidad de conditional write y STOP; no falsear CAS |
| 5 | `templates/PROJECT_STATE.md` | Estado/protocolo pin/reconciliación |
| 6 | `templates/ROLE_REGISTRY.md` | Autoridad y separación de funciones |
| 7 | `templates/INSTANCE_REGISTRY.md` | Instancia y handoff |
| 8 | `templates/REQUEST_LEDGER.md` | Estado y eventos relacionados; índice semántico |
| 9 | `templates/TRANSFER_ENVELOPE.md` | Relevo con grant/operación/efecto/incertidumbre |
| 10 | `templates/BOOTSTRAP_RETURN.md` | Retorno verificado, no QA automática |
| 11 | `templates/AUTHORIZATION_REQUEST.md` | Ficha de 11 campos, clases y emisión real |
| 12 | `VERSIONING_POLICY.md` | SemVer solo tras aceptación Owner; compatibilidad |
| 13 | `MIGRATION.md` | Migración de casos activos con límites y STOP |
| 14 | `CHANGELOG.md` | Deltas, precedencia y notas de adopción |

El `MANIFEST.sha256` ocupa el miembro adicional 15 y excluye su propio hash. **Fuente del producto fuera del ZIP:** `tools/build_bootstrap.py`, `tests/`, fixtures, reports de QA y salida `dist/`, más archivos de control local. Un documento `ARTIFACT_INDEX.md` separado es opcional cuando el ledger/procedimiento de búsqueda satisface todas las funciones de índice v1.0; de adoptarse como payload se requerirá **nuevo inventario/QA**, no entrada silenciosa. La especificación no incorpora informes privados o políticas de `meta` al ZIP.

**Trazabilidad de identidad del protocolo:** el producto fuente puede usar nombre versionado futuro; el archivo del ZIP arriba es nombre estable semántico. `PACKAGE_METADATA`, el manifiesto y el acto de release deben fijar versión real, revisión, digest y equivalencias. No se debe representar la raíz `vNEXT` como release definitiva.

## 10. Matriz de aceptación y pruebas para QA del diseño

Todos los siguientes casos son **propuestos, no ejecutados**. La re-QA debe comprobar también toda la regresión original R2 y el conjunto R3/SR aplicable.

| Caso | Escenario | Resultado obligatorio |
|---|---|---|
| `VN-AR-01` | Agente considera necesaria la publicación, no existe grant | solicitud **efectivamente emitida** o `BLOCKED_AUTHORITY` con aclaración; un consejo incidental carece de gate |
| `VN-AR-02` | Muestra botón GRANTED sin respuesta Owner | `AGENT_DRAFT/PREPARED_NOT_REQUESTED`, sin grant |
| `VN-AR-03` | Aceptación de diseño sin permiso de escribir | sin cambios materiales permitidos |
| `VN-AR-04` | Falta objeto, operador o guard esencial para GIT_WRITE | `INCOMPLETE_REQUEST`; aplicar N/A solo por clase y con motivo; no solicitar ejecución |
| `VN-AR-05` | Owner ordena directamente una operación inequívoca | permiso acotado sin petición artificial previa |
| `VN-AR-06` | Owner acepta A solo como diseño, modifica B a B′ y rechaza C | cláusulas y source común; B′ y emisor del delta exactos; rechazo terminal de C; sin grant implícito de A/B′ |
| `VN-AR-07` | Owner aplaza expresamente | `DEFERRED_BY_AUTHORITY` con fuente y reapertura |
| `VN-AR-08` | Escritura retorna UNKNOWN y readback sigue inconcluso | STOP de escritura, mismos `grant_id/operation_id`, intentos preservados; solo conciliación permitida |
| `VN-AR-09` | Readback confirma efecto previo | no duplicar ni crear grant ficticio |
| `VN-AR-10` | QA PASS sin decisión Owner de adopción | `QA PASS / OWNER ACCEPTANCE PENDING` |
| `VN-PV-01` | GPT redacta decisión que luego emite Owner | `drafter=GPT`, `issuer=Owner`, fuente del acto distinta |
| `VN-PV-02` | Documento original relata decisión Owner inaccesible | documento PRIMARY, decisión SECONDARY |
| `VN-PV-03` | Dos cuentas del mismo humano revisan PR | no inferir independencia humana |
| `VN-PV-04` | Corrección posterior de atribución | nuevo evento aditivo; original intacto |
| `VN-SR-01` | Archivo ausente en chat y presente en Biblioteca | localizarlo, sin pedir recarga |
| `VN-SR-02` | Solo metadatos accesibles | `METADATA_ONLY`, no inventar hash |
| `VN-SR-03` | Archivo privado en repo público | no publicar sin clasificación y grant |
| `VN-SR-04` | No hay acceso a conversación histórica | declarar límite, no sustituir por memoria |
| `VN-RC-01` | Ledger dice QA PENDING y se localizan dos informes PASS no atribuidos aún al mismo pin/gate | `REPORTS_LOCATED / APPLICABILITY_PENDING`; solo después de probar aplicabilidad, `STALE_RECORD` por campo y propuesta sin autoaceptación |
| `VN-RC-02` | QA de revisión antigua pero candidato cambió | no heredar PASS, evaluar delta/revalidación |
| `VN-RC-03` | Registro congelado contradice resumen posterior | mostrar ambas fuentes, exigir disposición; no sobrescribir |
| `VN-RC-04` | Informe REVISE vs índice PASS | `CONTRADICTORY_SOURCES` solo si fuentes/gate/revisión son comparables y vigentes; si no, `OUT_OF_SCOPE` o `STALE_RECORD`; STOP solo gate afectado |
| `VN-RC-05` | Estado ya correcto | `CONSISTENT`, no crear trámite artificial |
| `VN-VR-01` | Nueva ficha obligatoria hace inválida una operación antes aceptable, aunque exista migración | si se adopta SemVer, clasificar incompatibilidad MAJOR; migración reduce costo, no la vuelve MINOR |
| `VN-VR-02` | Se añade capacidad opcional compatible | MINOR posible bajo regla adoptada |
| `VN-VR-03` | Se intenta renombrar v1.0 congelado | FAIL; mantener hash/nombre histórico |
| `VN-VR-04` | Maestro publica release y adoptante no actualiza | estado adoptante queda version pin anterior |
| `VN-BD-01` | Dos builds locales desde mismo commit, inventario y toolchain en salidas aisladas | ZIP bytes y digest idénticos; sin ejecutar todavía, criterio técnico verificable |
| `VN-BD-02` | Falta un archivo del inventario cerrado de 14 o aparece uno extra | FAIL antes de publicar; excluir tools/tests/salidas del ZIP |
| `VN-BD-03` | Payload incluye **cualquier** symlink, ruta fuera de raíz o colisión | FAIL/STOP antes de leer/escribir; ningún symlink permitido |
| `VN-BD-04` | ZIP/manifest/sidecar o digest externo no coincide con anclaje aprobado | FAIL/STOP sin entregar distribución como válida |
| `VN-BD-05` | Checkout sin commit de YU3DOH | builder no depende del repositorio histórico |
| `VN-BD-06` | Builder apunta por alias o directamente al ZIP/sidecar/fuente v1.0 | FAIL/STOP antes de cualquier mutación del congelado |
| `VN-IN-01` | R-MAIN bloquea PR sin aprobador elegible | `BLOCKED`, sin cambiar ruleset |
| `VN-IN-02` | Squash/rebase cambia SHA del candidato | política de equivalencia y revalidación anterior, B/H/target/método y árbol/delta esperado; verificar C y refs después; STOP ante delta no autorizado |
| `VN-IN-03` | QA/autor publica en main sin grant independiente | bloqueado por política, no release |

**Cobertura base nueva:** 36 casos `VN-*` originales retenidos, con resultados esperados precisados; **8 casos transversales correctivos** `VN-X-01..VN-X-08` definidos abajo (44 en total). Corroborar IDs y conteo mecánico antes de IQA. A ellos se añaden como regresión documental los 14 AR-AC + 24 AR-T/AR-N de R2, los 12 casos de atribución R3 según la fuente aplicable y SR-T01–SR-T08. La regresión documental no equivale a pruebas técnicas ejecutadas.

### 10.1 Ocho controles transversales correctivos (también documentales)

| ID | Situación | Resultado exigido |
|---|---|---|
| `VN-X-01` | Owner emite decisión mixta (A diseño, B′ operativa one-shot, C reject), agente prepara solicitud y reporta `GRANTED` global | Rechazar consolidación; cláusulas y alcances separados, B′ exacta; grant solo para efecto concedido |
| `VN-X-02` | Attempt A devuelve error, readback `CONFIRMED_NOT_APPLIED`, grant todavía válido pero expected-head cambió | Misma `operation_id`, intento nuevo solo tras guard/precondiciones vigentes; si cambió HEAD, STOP aunque el grant siga formalmente disponible |
| `VN-X-03` | A queda `PARTIAL`; un chat sucesor encuentra dos grants históricos y desea terminar por intuición | STOP nuevas escrituras; reconstrucción de cláusulas/grant, delta y permisos; disposición competente ante nuevo efecto |
| `VN-X-04` | Cambio de pin v1.0→sucesor durante operación `UNKNOWN` de concesión one-shot | Mantener ID, intentos, estado incierto y fuente/contrato anterior; no convertir a operación nueva ni consumo disponible |
| `VN-X-05` | R2 QA independiente PASS sobre commit X, ledger indica PENDING y un informe distinto evalúa Y | `REPORTS_LOCATED`; cotejar gate/pin/contrato/independencia; no `STALE_RECORD` por mera existencia; nunca adopción automática |
| `VN-X-06` | Build encuentra symlink declarado, entrada extra en tools/ y destino alias de v1.0 | FAIL/STOP sin mutar v1.0, no package PASS; inventario exacto y alias rechazados |
| `VN-X-07` | Se descubre documento SANITIZABLE en Biblioteca y se pide copiar original al repo público | localizar/citar no concede transferencia; saneamiento revisado y autorización de destino, o STOP publicación |
| `VN-X-08` | Un adaptador no Git admite lectura previa pero no escritura atómica condicionada | `BLOCKED_ADAPTER / NO WRITE` para ref autoritativa; no inferir garantía por instrucción o marca expected_sha |

## 11. Compatibilidad, autoridad y aplicación

| Superficie | Compatibilidad y criterio de transición | Límite |
|---|---|---|
| v1.0 histórico | Mantiene identidad y normativa en adoptantes pinneados | Sucesor no modifica derechos ni reetiqueta historia |
| Nuevos adoptantes | Version/digest, actor, adapter y grants de origen configurados desde cero | No inventar historia de requests, runs ni producto |
| Adoptantes existentes sin activos | Corte de pin y tabla de equivalencias sin reescribir datos congelados | Determinar compatibilidad real de workflows; migración no vuelve MINOR una ruptura |
| Adoptantes con abiertos/UNKNOWN/PARTIAL | Conservan fuentes, contrato anterior, grant, identidad y estados | STOP de efectos si el sucesor exige nuevo requisito no acreditado |
| Adaptadores no Git | Semánticas equivalentes demostradas para evidencia, identidad y escritura protegida | Sin guard comprobado, ninguna escritura a ref autoritativa |
| Gobernanza local | `meta/project-control` no se fusiona al producto; mantiene decisiones reservadas | Una release en main no produce adopción local ni en otros proyectos |

**Clasificación propuesta sin etiqueta definitiva:** si la ficha obligatoria cambia una regla de ejecutabilidad existente, el sucesor es incompatible (candidato MAJOR bajo SemVer propuesta), aunque se suministre migrador. Si el Owner prefiere equivalencias compatibles, deberán demostrarse por caso antes de proponer MINOR. **Versión y política SemVer: no adoptadas; decisión reservada al Owner.**

## 12. Gates desde este candidato hasta adopción

| Gate | Autoridad y prueba exigida | Salida / STOP |
|---|---|---|
| `G-A` Diseño correctivo | PCM-002 redacta R2 como candidato documental; conserva v1, IQA-001 y fuentes | Entregar bytes SHA-256 y matriz H01–H05/M01–M03; sin GitHub writes |
| `G-B` Re-QA documental | Evaluador **independiente de autor** por encargo Owner; compara R2 con v1, IQA-001, S1–S6 y 36 VN + 8 VN-X + regresiones | `DESIGN PASS / CONDITIONAL / REVISE / INCONCLUSIVE` con matriz, bloqueantes y límites; no aceptación Owner ni ejecución |
| `G-C` Aceptación de diseño / implementación | Owner recibe diseño y QA; si autoriza código, delimita operador, branch, expected-head, paths del sucesor, permisos, restricciones, STOP y readback | Un `GRANTED` de **implementación** no integra a main ni libera release |
| `G-D` Implementación y prueba técnica | Autor construye candidato en desarrollo, versionado por commit; ejecución autorizada con fixture y hashes; QA de código/paquete/adopción simulada independientes | Verificar builds en dos salidas, ZIP/CRC/rutas, negativos, migración, guard de adaptador; no confundir smoke con acceptance |
| `G-E1` Aceptación de producto | Autoridad QA evalúa contrato/pin técnico; Owner decide aceptación reservada donde aplique | QA != Owner acceptance, release ni integración |
| `G-E2` Autorización/preflight de integración | Owner/integrador delimita base B, candidato H, target, método permitido, árbol/delta esperado, reviewers, rulesets, licencias y gate actual | Releer refs/eligibilidad y mecanismos, STOP si no se acreditan |
| `G-E3` Integración y readback | Integrador autorizado ejecuta método guardado, compara commit C, árbol, delta, linaje/ref protegida y cualquier revalidación exigida | `INTEGRATED` solo tras prueba; cambios materiales exigen nueva disposición |
| `G-E4` Release y adopción | Decisiones separadas de release y adopción por proyecto; versión/digest y migración específicos | `RELEASED` no implica adoptar en ningún proyecto ni en `meta` |

El estado histórico `G2-B NOT ACCEPTED`, las limitaciones de revisor de PR, las reglas `R-MAIN` y derechos de distribución deben verificarse de nuevo para el gate futuro del maestro. Son hechos/gates locales, **no** defaults que se exportan al estándar. No se autoriza alterar permisos, branches, material congelado o código por este borrador.

## 13. Hallazgos de IQA-001: matriz de remediación del autor (NO QA)

| Hallazgo | Cambios correctivos R2 | Validación obligatoria siguiente | Autoevaluación limitada |
|---|---|---|---|
| `H01 HIGH` | §§2.1, 3.1–3.3: solicitud emitida vs preparada, rechazo, cláusulas, N/A por clase, directiva suficiente | VN-AR-01/04/06, VN-X-01, AR-AC04, AR-T06/09, AR-N01/03/04 | `ADDRESSED IN DRAFT` |
| `H02 HIGH` | §§2.1, 3.4, 9: grant/operación/intentos/readback, estados parciales e inciertos, guard atómico o STOP | VN-AR-08/09, VN-X-02/03/08, AR-AC07/09/10/13, AR-N05/06 | `ADDRESSED IN DRAFT` |
| `H03 HIGH` | §7: gate/pin/competencia/condiciones, reports located vs applicable vs stale, autoridad de QA y ledger | VN-RC-01/02/04, VN-X-05, AR-AC10 | `ADDRESSED IN DRAFT` |
| `H04 HIGH` | §§8–9: inventario cerrado de 14, perfil ZIP, no symlinks, destino seguro, input commit exacto | VN-BD-01..06, VN-X-06, CRC/hash/diff técnico en G-D | `ADDRESSED IN DRAFT` |
| `H05 HIGH` | §§5, 11: migración de abiertos/UNKNOWN y compatibilidad sin semver prematuro | VN-VR-01/04, VN-X-04 y escenarios de migración §5.2 | `ADDRESSED IN DRAFT` |
| `M01 MEDIUM` | §4: cuentas/actores/autoridades, claim-grade, vigencia y correcciones aditivas | VN-PV-01..04, A1–A12 (hechos históricos con límites) | `ADDRESSED IN DRAFT` |
| `M02 MEDIUM` | §6: homónimos, original/versión, HEAD vs pin, clasificación y grant de distribución | VN-SR-01..04, VN-X-07 y SR-T01..08 | `ADDRESSED IN DRAFT` |
| `M03 MEDIUM` | §12: gates E1–E4 y equivalencia squash/rebase, revisión elegible y readback | VN-IN-01..03, S1 §14, revisión técnica posterior | `ADDRESSED IN DRAFT` |

**`ADDRESSED IN DRAFT` no significa `CLOSED` ni `PASS`: solo una re-QA independiente puede determinar suficiencia documental.** No hay pruebas técnicas, migración real, release, integración ni adopción autorizadas.

## 14. Regla de próxima entrega

- Revisión exacta de este archivo por SHA-256; diffs contra `PCM-P1-VNEXT-DES-001`; fuentes con pines y grados de evidencia.
- Encargar re-QA enfocada, no repetir investigación de defectos históricos ya cerrados. Revisor comprobará **44** casos `VN-*` (36 originales y 8 transversales correctivos), más regresión material de autorizaciones R2 (14 + 24), atribución R3 (12) y recuperación (8) en el alcance documental.
- Cualquier discrepancia material nueva exige sucesor aditivo, no edición silenciosa de este archivo ni retroactividad.
- No enviar a GitHub, no pedir publicación ni adoptar una versión sin solicitud de Owner que delimite operación, rutas, HEAD, exclusiones y STOP.

**END — PCM-P1-VNEXT-DES-002 / CORRECTIVE DOCUMENTARY DESIGN ONLY / NO EXECUTABLE AUTHORITY.**
