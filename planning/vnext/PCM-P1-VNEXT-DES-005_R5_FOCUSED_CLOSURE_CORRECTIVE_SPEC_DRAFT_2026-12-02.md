# PROJECT CONTROL MASTER — Especificación consolidada del sucesor portable

**Expediente:** `PCM-P1-VNEXT-DES-005 / R5`  
**Estado:** `FOCUSED CORRECTIVE DESIGN DRAFT / AUTHOR SELF-REVIEW ONLY / INDEPENDENT RE-QA NOT PERFORMED ON R5 / NOT OWNER-ACCEPTED / NOT IMPLEMENTED / NOT RELEASED`  
**Fecha de preparación de R5:** 2026-12-02 (pines históricos de consulta preservados)  
**Alcance del trabajo:** conciliación del informe recibido y preparación local de sucesor documental bajo Etapa A; ninguna autorización para escribir en GitHub, activar QA, alterar permisos, integrar, adoptar o emitir release.  
**Relación:** revisión documental aditiva **sobre R4**, `PCM-P1-VNEXT-DES-004_R4_FOCUSED_CORRECTIVE_SPEC_DRAFT_2026-12-02.md` (76,954 bytes; SHA-256 `9afa9f9f07706b5efaf47020e20d9af5039aef759c3a46cd66265dd28b606eaa`), evaluada por `PCM-P1-VNEXT-DES-004_IQA-004_INDEPENDENT_REPORT.md` (26,429 bytes; SHA-256 `bd54589ef4f4a07e8b3a5a16214e3be92738d701b3eb7f29f80505fc4359fdff`; **DESIGN REVISE**, único hallazgo `M03 PARTIAL`; `H01/H02/H03/H04/H05/M01/M02 CLOSED DESIGN`). Los antecedentes R3 (`db3aeff89a3ceb6ba1c3f62e0c31f403207754532219ae51c94b452977ee4df7`), R2 (`b5127353d42d66d983a9e5e3543e26fdedfc31e1484655d0b6cf70c73630db06`) y DES-001 (`0a51733beb9d949a893f96266314be9687efd5eb14c220e9d467785e89a6b1fd`) permanecen preservados. **R5 aún no tiene QA independiente.** Ningún congelado se sobrescribe; no existe autorización para publicación o implementación.
**Importante:** las palabras MUST/SHOULD de este borrador describen **requisitos candidatos**, no una norma ya vigente.

## 0. Resultado ejecutivo y límites

Se propone un sucesor del protocolo/Bootstrap v1.0 que incorpore **seis mejoras** sin crear una infraestructura adicional ni imponer una tecnología de almacenamiento nueva. Esta revisión es una respuesta **focalizada** a IQA-004 sobre R4: corrige solo la competencia de **cierre de integración M03**, preservando los siete hallazgos `CLOSED DESIGN` dictaminados por IQA-004, sin añadir funcionalidades. **No constituye QA independiente, aceptación ni autorización para implementar o publicar.**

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

**Informes históricos de QA de autorizaciones R2 localizados por coordinación en archivos accesibles, pero NO recibidos ni verificados por las IQA externas de vNEXT:** `PCM-GOV-AUTHREQ-DES-002_IQA-002_CHATGPT_REPORT.md`, `PCM-GOV-AUTHREQ-DES-002_IQA-002_GROK_REPORT.md`, y anexo complementario de Grok. ChatGPT verificó 14/14 AR-AC y 24/24 escenarios documentales; Grok completó 14 criterios y los escenarios mediante informe+anexo. F1/F2/F3 cerrados **solo en diseño**. La afirmación de disponibilidad es una observación local de coordinación, no evidencia transferida al evaluador; para reconciliar un gate histórico, verificar los originales, su revisión y encargo, resultados, independencia exigida y umbral de agregación. No declarar el ledger desactualizado solo por el relato. Los originales no quedan incorporados automáticamente al repositorio público.

**Regla de precedencia del borrador:** contratos y decisiones históricas siguen vigentes únicamente dentro de su alcance. Este documento no altera sus bytes. Si el diseño nuevo contradice un contrato vigente, se identifica la incompatibilidad y se detiene su adopción hasta disposición competente.

## 2. Modelo funcional e identidades: una única fuente lógica de eventos

El sucesor no impone YAML, SQL, carpetas ni un servicio permanente. Sus campos pueden representarse en documentos versionados, un ledger o equivalente. **Las identidades y relaciones sí son obligatorias.** El ledger/índice es una proyección reconstruible de hechos, no sustituto de actos verificables.

| Objeto | Identidad y cardinalidad | Invariante |
|---|---|---|
| `Requirement` | `requirement_id`; cero o más peticiones por requisito | Todo requisito material reconocido conserva estado, procedencia y autoridad de disposición, aunque no exista solicitud ejecutiva todavía |
| `Request` | `request_id`; 0..N por requisito; 0 ante directiva Owner sin petición previa | Distinguir `NOT_APPLICABLE_DIRECT_DECISION`, `PREPARED_NOT_REQUESTED`, `REQUEST_EMITTED_PENDING` y estados `DECIDED_*`. Un evento directo sin Request no inventa petición ni se codifica como `UNKNOWN`; la petición emitida exige prueba de entrega, destinatario y fecha |
| `Decision` | `decision_id`; 1..N cláusulas | Acto efectivamente emitido por autoridad competente; proyecto, versión de control y alcance efectivo |
| `DecisionClause` | `clause_id`, `decision_id`, `decision_domain=CONTENT/EXECUTION/OTHER`, `outcome`, `modified_text`, exclusiones | Aceptar o modificar solo diseño (`ACCEPT[_MODIFIED]`) y conceder ejecución (`GRANTED[_MODIFIED]`) pertenecen a dominios diferentes; un mensaje mixto no se resume en GRANTED global |
| `Grant` | `grant_id` referido a una o varias cláusulas de efecto concedido | Tipo `ONE_SHOT` o `REUSABLE_WITHIN_SCOPE`, vigencia, condiciones, actor/delegación, operaciones permitidas, exclusiones y evidencia de autoridad restante; aceptación de diseño no genera grant operativo |
| `Operation` | `operation_id` estable; exactamente un alcance lógico definido por grant/cláusula | Una operación referencia grant efectivo y objetos/precondiciones; `operation_id` **no** acredita idempotencia técnica |
| `Attempt` | `attempt_id` único; 0..N por operación | Distinto del ID de operación; fase, respuesta de herramienta, efecto observado, hora y evidencia de cada intento |
| `EvidenceSource` | `evidence_id`/revisión/locator/bytes o limitación | Distinguir original, copia exacta, fragmento, resumen o metadatos; custodio y clasificación |
| `Claim` | `claim_id`, predicado, fuente, grado, alcance | Atribuir `PRIMARY_OBSERVED`, `SECONDARY_ATTRIBUTED`, `INFERRED_WITH_BASIS`, `UNKNOWN` **por afirmación** |
| `Verification` | `verification_id`, `operation_id`, `attempt_id?`, revisiones antes/después | Readback de efecto completo/parcial/ausente/desconocido; identidad de delta y limitaciones |
| `Disposition` | `disposition_id`, actor autorizado, competencia, vigencia, sucesión | Un análisis recomienda; la decisión efectiva modifica el estado autoritativo mediante escritura autorizada, no reescribe registros congelados. Para `INTEGRATION_CLOSURE`, el emisor es Control o delegado con **competencia de cierre explícita**, nunca un verificador solo por verificar evidencia |
| `QAReview` | `qa_id`, gate, candidato, revisión, contrato y evaluador | Resultado y suficiencia aplicables solo al objeto/caso realmente evaluado, con condiciones independientes de Owner acceptance/integration |

El dato puede vivir en un mismo registro físico. Las referencias pueden ser IDs directos o relaciones verificables equivalentes. **No crear un nuevo backend por esta especificación.**

### 2.1 Reglas de enlace y precedencia

1. Un `Request` emitido enlaza requisito y actor destinatario. Una directiva Owner directa enlaza `Decision` al requisito con `request_status=NOT_APPLICABLE_DIRECT_DECISION`, sin inventar Request ni tratar ausencia de petición como `PENDING` o `UNKNOWN`. Si un Request sí existió, preserva su identidad y estado decidido por cláusula.
2. Cada cláusula de decisión tiene `source_id`, dominio `CONTENT/EXECUTION/OTHER`, resultado, cobertura material, efecto de ejecución (`true/false/unknown`) y alcance autorizado. `ACCEPT_MODIFIED` en CONTENT da `DESIGN_ACCEPTED_MODIFIED` con `execution_authorized=false`; `GRANTED_MODIFIED` en EXECUTION crea solo el grant de su alcance explícito. Una cláusula `REJECT` terminal no se reabre por temporizador ni inferencia. Si el Owner modifica B por B′, registrar B′ exacta y autor del delta.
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

### 3.3 Máquina de estados: solicitud, decisión por cláusula y trabajo (dominios separados)

| Hecho y dominio | Estado de solicitud (si existe) | Decisión/cláusula y cierre de contenido o trabajo | Efecto operativo |
|---|---|---|---|
| Consejo incidental sin acción material necesaria | `NOT_APPLICABLE` | `OUT_OF_SCOPE_NO_ACTION` | Ninguno |
| Agente redacta ficha sin entregarla | `PREPARED_NOT_REQUESTED` | `PREPARED / ACTION_PENDING`, **no cierre** si la acción es necesaria | Ninguno |
| Solicitud emitida con entrega demostrada y sin respuesta Owner | `REQUEST_EMITTED_PENDING` | `PENDING_OWNER_DECISION` exclusivamente para lo solicitado | Ninguno |
| Owner emite instrucción directa competente sin Request previo | `NOT_APPLICABLE_DIRECT_DECISION` | Registrar `Decision` y cada cláusula; sin petición ficticia | Solo si concesión operativa suficiente, vigente y autenticada |
| Owner acepta contenido/diseño inalterado | `DECIDED_ACCEPTED_DESIGN_ONLY` si hubo Request; si no, N/A directo | `ACCEPT` en `CONTENT` → `DESIGN_ACCEPTED` | `execution_authorized=false` |
| Owner acepta contenido B solo como B′ modificado | `DECIDED_ACCEPTED_DESIGN_MODIFIED` si hubo Request; si no, N/A directo | `ACCEPT_MODIFIED` en `CONTENT` → `DESIGN_ACCEPTED_MODIFIED`, B′ y autor del delta | `execution_authorized=false`; sin grant |
| Owner autoriza efecto delimitado inalterado | `DECIDED_GRANTED` si hubo Request; si no, N/A directo | `GRANTED` en `EXECUTION` → `AUTHORIZED_IN_SCOPE` | Grant solo de efecto, clase, actor y condiciones concedidos |
| Owner autoriza efecto B′ modificado | `DECIDED_GRANTED_MODIFIED` si hubo Request; si no, N/A directo | `GRANTED_MODIFIED` en `EXECUTION`, B′ exacto y fuente del delta | Grant únicamente dentro del alcance modificado, no del borrador B |
| Owner rechaza una cláusula | `DECIDED_REJECTED` si hubo Request; si no, N/A directo | `REJECT` → `REJECTED_BY_AUTHORITY`, cierre negativo terminal hasta nuevo acto competente explícito | Prohibido para la cláusula |
| Owner aplaza | `DECIDED_DEFERRED` si hubo Request; si no, N/A directo | `DEFER` → `DEFERRED_BY_AUTHORITY`, responsable y reapertura | Sin ejecución hasta reactivación competente |
| Owner pide revisar | `DECIDED_REVISE` si hubo Request; si no, N/A directo | `REVISE` → `REVISE_REQUIRED` | No agrega permiso de QA/implementación |
| Autoridad/objeto insuficiente | `BLOCKED_AUTHORITY`; o solicitud aún no emitida identificada como tal | Pregunta material específica y STOP del efecto | Ninguno |
| Readback demuestra efecto autorizado exacto | Se conserva decisión y estado de la Request | `VERIFIED_COMPLETE` **de esa operación**, no cambia aceptación/release/adopción | No recrea permiso ni aceptación |

**Regla de transición determinante:** registrar por separado `request_status`, `decision_domain`, `decision_outcome`, `work_status` y `execution_authorized`. La ausencia de Request por directiva Owner no es petición pendiente. En un mensaje mixto, cada cláusula tiene resultado propio y el mismo `decision_source_id`; una aceptación de contenido no se convierte en `GRANTED_MODIFIED` por incluir B′. `REJECT` se reconoce aunque los botones UI no lo ofrezcan. El agente no convierte borradores en decisiones ni inventa `DEFERRED_BY_AUTHORITY`.

**Botón y silencio:** (a) si el botón aparece en un borrador no emitido, `PREPARED_NOT_REQUESTED`; (b) si acompaña una solicitud efectivamente entregada, `REQUEST_EMITTED_PENDING`. En ambos casos, sin acto Owner = ningún grant. La clasificación depende de la evidencia de **emisión**, no del botón. Una directiva Owner inequívoca puede prescindir de Request sin prescindir de la prueba de autoridad/alcance.

### 3.4 Transiciones de grants, intentos, recuperación y verificación

| Resultado observado | Efecto y autoridad restante | Escrituras admitidas antes de otra comprobación |
|---|---|---|
| `PREPARED` y aún sin intento | `AVAILABLE` únicamente si grant vigente, actor/delegación, ámbito y precondiciones acreditados | Primera escritura conforme a guard real del adaptador |
| `SUBMITTED`, error/timeout sin efecto demostrado | `UNKNOWN`, no inferir `APPLIED` o `CONSUMED` | **Ninguna**; solo lectura de conciliación permitida |
| Readback insuficiente después de `UNKNOWN` | `EXECUTION_UNCERTAIN` / autoridad restante `UNKNOWN` | **Ninguna**; nueva lectura permitida, nunca retry ciego |
| `CONFIRMED_APPLIED` de operación completa y exactamente identificada | `CONSUMED` para one-shot de ese efecto | **Ninguna** para duplicar; otro efecto necesita grant nuevo que lo cubra |
| `CONFIRMED_NOT_APPLIED` concluyente | `AVAILABLE/CONDITIONAL` solo si grant aún válido y el reintento de **la misma** operación está cubierto | Otro `attempt_id` bajo igual `operation_id`, solo tras revalidar actor, condiciones, riesgo, expected-head actual y guard condicional real |
| `PARTIAL` con subconjunto o delta distinto | `CONDITIONAL/UNKNOWN`, conservar por subefecto aplicación/ausencia/incertidumbre; no inferir consumo total | **Ninguna mutación sobre la operación parcial ni sobre sus objetos/refs potencialmente afectados**, incluida la continuación de esa misma operación; solo se admite documentación en una superficie de control disjunta si existe grant de publicación independiente, guard y aislamiento acreditados (§3.4.1) |
| Sin guard atómico verificable sobre ref autoritativa | `BLOCKED_ADAPTER / NO_WRITE` | **Ninguna** aunque el grant sea válido; capacidades del medio se prueban en gate técnico |
| Relevo o cambio de protocolo | conservar contrato, cláusula, grants, operación, intentos, readbacks y autoridad restante | **Ninguna** mientras no se comprueben identidad, condiciones, competencia, efectos y guard actualizados |

**Salida obligatoria de `PARTIAL`:**

1. Conservar en modo **PREPARED / UNPUBLISHED** la evidencia del `operation_id`, intentos y readbacks procedentes de lecturas autorizadas; clasificar cada subefecto y reconstruir el delta frente a estado esperado y HEAD real. Su publicación durable exige **otra autoridad y otra guarda**, conforme a §3.4.1; un archivo preparado en chat no equivale a custodia durable.
2. Comparar las cláusulas/grants de origen, modo `ONE_SHOT`, autoridad consumida por efecto, límites de retry/continuación, identidad del operador y delegación vigente, precondiciones, secuencia, riesgo y exclusiones. **Un grant histórico no se considera disponible por existir en el archivo.**
3. Obtener acto de **autoridad competente** con `RECOVERY_DISPOSITION` vinculada a ese `operation_id` y delta: `CLOSE_APPLIED`, `CLOSE_BLOCKED`, `CONTINUE_SAME_OPERATION_UNDER_ORIGINAL_GRANT` o `NEW_GRANT_REQUIRED`. **La mera preparación de la disposición por el agente no es un acto emitido.** Publicarla en registro de control requiere autorización documental/guard separados (§3.4.1). La tercera opción solo es válida si el grant original cubre expresamente la recuperación, no cambia ninguna condición material y no se duplica un efecto consumido; la competencia del analista/coordinador para acreditarlo debe estar delegada. Si cambian actor, riesgo, objeto, orden, alcance o precondiciones, obtener nueva decisión del Owner/delegado válido antes de cualquier continuación.
4. Antes de reanudar una **mutación afectada**, exigir evidencia durable/referenciable de lectura y disposición competente, y revalidar inmediatamente HEAD, control, parent/base, permisos, actor, riesgo, alcance, orden e integridad y guard atómico del adaptador. Si no hay canal para documentar, el producto sigue bloqueado y se retorna el paquete de evidencia al custodio autorizado. Una discrepancia material o prueba insuficiente mantiene STOP; nunca se repite un efecto `CONFIRMED_APPLIED`.

**Readback mínimo para Git/ref:** identificar intake/revisión de control, `expected_head` aprobado, `observed_head_prewrite` y cabeza posterior, parent/linaje del commit real frente a método autorizado, árbol, paths y Git blobs del delta, refs protegidas, exclusiones y ausencia de cambios no previstos; para squash/rebase comparar también árbol y delta autorizado con identidad distinta. Si la revisión intermedia se movió, reconciliar en lectura y tratar nueva precondición conforme al alcance: nunca presentar lectura previa, `force=false`, `operation_id` o campo `expected_sha` como prueba de CAS real. Guard equivalente debe ser acreditado en el backend; si no, `BLOCKED_ADAPTER`.

### 3.4.1 Frontera de STOP y canal independiente de evidencia — correctivo R4 / H02

**Dos dominios de escritura sin herencia de permisos.** Definir `affected_write_set` como operación original, refs, objetos y efectos con estado `PARTIAL/UNKNOWN` (incluidos efectos potencialmente afectados que el readback aún no descarta). El estado `PARTIAL` impide **toda mutación en ese conjunto**, incluso «completar la misma operación» o escribir un checkpoint directamente sobre el objeto afectado. Solo son admisibles lecturas de conciliación dentro del alcance autorizado.

El `control_evidence_store/ref` es una superficie distinta del `affected_write_set`. **Registrar evidencia no es reintentar la operación** y no consume ni reactiva su grant; tampoco constituye una excepción genérica para cualquier escritura. Hay dos rutas deterministas:

- **Ruta CE-A — Publicación documental ya autorizada.** Un custodio/operador identificado tiene un `CONTROL_RECORD_WRITE` expreso y vigente para la ruta exacta del control, ajena a los objetos afectados, con guard efectivo y política de clasificación. Primero prepara evidencia de lectura y localizadores (incluidos `attempt_id`, delta y estado incierto). Verifica separación **semántica y técnica** del destino, competencia, vigencia, rutas, expected-head del control y que la publicación no ejecuta ni modifica el efecto parcial. Después publica solo el **registro de evidencia** y, por acto competente separado, la **disposición emitida**; hace readback de ese registro y conserva su revisión/bytes. La publicación puede realizarse en el mismo repositorio solo si la separación de refs/rutas y los efectos del medio están acreditados; estar en otra rama no demuestra por sí solo aislamiento. El grant de control **no** habilita ninguna mutación del producto.
- **Ruta CE-B — Sin canal o grant documental demostrado.** No se escribe ni en el conjunto afectado ni en una supuesta rama de control. Se conserva un retorno `EVIDENCE_PREPARED_NOT_PUBLISHED`, con original de la decisión si existe, fuentes, readbacks, incertidumbres, custodio y destinatario competente, para que un publicador debidamente autorizado registre el expediente. Un mensaje o archivo preparado no se declara durable. La falta de publicación **no** se interpreta como permiso para continuar, y no crea un aplazamiento del Owner.

**Gate de reanudación:** `RECOVERY_DISPOSITION` efectivamente emitida y trazable, evidencia pertinente disponible según contrato, grant/actor/objeto/precondiciones/orden aún válidos y guard real verificado **antes** del nuevo intento. Ante duda sobre aislamiento, competencia, continuidad o publicación requerida: `STOP_PRODUCT_WRITE`. Si la política exige publicación durable previa y esta no existe, continúa STOP. El registro de control y la recuperación productiva llevan operaciones y permisos independientes.

**Casos de aceptación H02:** (a) `PARTIAL` con canal CE-A válido → registrar evidencia/disposición con readback propio, **sin** escribir el producto; (b) mismo caso sin grant CE-A → retornar `PREPARED_NOT_PUBLISHED` y mantener bloqueo; (c) intento de terminar la misma operación bajo grant histórico no reconciliado → STOP; (d) después del acto competente, readback del conjunto afectado y nuevo preflight → permitir únicamente la continuación expresamente cubierta.

**Estado mínimo durable por operación:** `grant_id`, `issuer`, `source_grade`, `decision_id`, `clause_id`, `grant_mode`, `granted_scope`, `excluded_scope`, vigencia, operador y delegación, `operation_id`, `intake_revision`, `before_revision`, `approved_expected_head`, `attempts[attempt_id,phase,tool_result,observed_effect,evidence]`, `last_confirmed_effect`, `remaining_authority`, `recovery_disposition`, `recovery_action`, límites y fuente. Un ID lógico correlaciona, no implementa idempotencia técnica.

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

## 6. IMP-04 — Recuperación documental y transferencias con permiso comprobado

- `PC-SR-01`: determinar nombre literal, alias, revisión/digest esperado, fuente y propósito. **Secuencia mínima de búsqueda:** (1) adjuntos/contexto accesible, archivos del Project y Biblioteca por nombre literal; (2) variantes relevantes por nombre/contenido cuando falte coincidencia; (3) repositorio con commit pinneado para evidencia histórica y HEAD verificado aparte para estado presente; (4) otras superficies conectadas **solo si están habilitadas y el propósito autoriza buscarlas**. No ampliar a datos personales ajenos ni afirmar acceso universal.
- `PC-SR-02`: resultado `DIRECT_BYTES / INDEXED_TEXT / METADATA_ONLY / UNAVAILABLE`. Calcular SHA-256 **solo sobre bytes efectivamente leídos**, sean originales o copia; registrar `hashed_object=ORIGINAL | COPY | OTHER`, `bytes_accessed=true`, digest y localizador. Un digest anunciado en metadatos no es digest recalculado.
- `PC-SR-03`: identidad de copia exacta exige comparar su digest contra un anclaje confiable del original (o comparación directa de bytes). Un digest calculado de copia sin anclaje prueba **únicamente identidad de la copia**, no su equivalencia al original ni la procedencia de actos narrados. Calificar cada `Claim` por su propia evidencia.
- `PC-SR-04`: abrir la versión pertinente cuando sea necesario examinar contenido. Desambiguar homónimos por versión, localizador, hash y ámbito; si hay conflicto mantener fuentes separadas y explicitar bloqueo. No inferir prelación por nombre/fecha sin autoridad.
- `PC-SR-05`: mantener `PINNED_HISTORICAL_SOURCE` distinto de `OBSERVED_CURRENT_HEAD`; la precedencia depende de revisión, rol y gate, no del HEAD más nuevo por sí solo.
- `PC-SR-06`: `PUBLICABLE` solo dentro de clasificación/permiso para **esos bytes y destino**; `SANITIZABLE` solo copia revisada con grant propio; `CONFIDENTIAL/UNCLASSIFIED` no se exponen públicamente sin disposición competente. Descubrir archivo no autoriza copiarlo ni enviarlo a terceros.
- `PC-SR-07`: para **cualquier transferencia privada a otro chat, cuenta, proveedor o destinatario**, incluso dentro de la misma plataforma, registrar actor y destinatario efectivo, origen y clasificación, bytes/digest exactos autorizados, superficie/canal, propósito, límites de acceso, retención y grant explícito aplicable. Verificar si el medio permite el acceso; una conexión o un grant genérico de investigación no autorizan transportar documentación confidencial. Si falta cualquiera de estas bases materiales: `TRANSFER_BLOCKED` y petición al Owner/delegado competente.
- `PC-SR-08`: reutilizar un localizador confiable cuando evite duplicados; materialización temporal necesaria para comparar no implica publicación o custodia nueva permanente. Ante ausencia en fuentes efectivamente accesibles usar `NOT_LOCATED_IN_ACCESSIBLE_SOURCES`, no `DOES_NOT_EXIST`. No solicitar recarga hasta comprobar fuentes pertinentes.

**Casos de frontera:** (a) original inaccesible/copia con hash calculado y digest externo confiable: identidad de bytes acreditable sin elevar autoría narrada; (b) misma copia sin digest del original: hash de copia válido, equivalencia con original `UNVERIFIED`; (c) clasificación `SANITIZABLE`: solo copia saneada revisada y autorizada a destino; (d) envío privado a chat externo sin grant de bytes/destinatario: STOP, aunque ambas sesiones sean de la misma cuenta. Conserva SR-T01–SR-T08 como regresión documental.

## 7. IMP-05 — Reconciliación de índices, informes y gates de QA

### 7.1 Entidades distintas y agregación de un gate

**Separar cuatro estados**: (1) `REPORTS_LOCATED`, archivos con identidad accesible; (2) `REPORTS_APPLICABLE`, cada reporte corresponde al mismo `gate_id`, candidato/hash, contrato, alcance, designación e independencia exigida; (3) `QA_GATE_SATISFIED`, el **conjunto** satisface umbral, categorías, resultados e independencia y tiene **acto de agregación competente**, con condiciones tratadas por el contrato; (4) `LEDGER_UPDATED`, cambio de índice publicado con autoridad y readback. **Ninguno implica aceptación Owner, integración, release o adopción.**

**Contrato de suficiencia y agregación:** registrar para el gate `candidate_revision`, `contract_revision`, `required_review_count`, `required_review_classes`, `required_result_class`, `required_independence`, `assigned_reviewers`, `conditional_findings_policy`, `qa_gate_aggregation_authority`, `product_acceptance_authority`, fecha/corte, `review_ids`, decisiones individuales y condiciones, y `aggregate_disposition_id/source`. Una misma fuente puede satisfacer cero o un criterio según contrato; dos PASS para gate que exige tres = `QA_GATE_PENDING`, aunque el campo "informes recibidos" esté desactualizado. Cada evaluador QA competente dictamina **su informe individual**. La **suficiencia conjunta** exige un acto distinto de la autoridad de agregación identificada por la política del gate; el coordinador documental no puede inventar tal acto ni reemplazarlo con un conteo. La autoridad de aceptación del producto es otro campo y otro gate.

**Clasificación por afirmación/campo** (admite varios resultados simultáneos con su alcance):

| Estado | Precondición y efecto |
|---|---|
| `CONSISTENT` | Índice y fuentes competentes coinciden sobre ese campo exacto |
| `REPORTS_LOCATED / APPLICABILITY_PENDING` | Documentos hallados; falta encargo, alcance, revisión, competencia o condición |
| `REPORTS_APPLICABLE / QA_GATE_PENDING` | Informes aptos individualmente, pero falta cantidad/clase/resultado/condición o decisión de suficiencia |
| `STALE_RECORD` | Una fuente competente, vigente y **aplicable** posterior demuestra el delta de un campo específico del índice; no altera otro gate |
| `MISSING_EVIDENCE` | Falta prueba para el campo o el cumplimiento del criterio |
| `UNRESOLVED_AUTHORITY` | Emisor/designación, competencia, vigencia o delegación no acreditados para dictaminar ese objeto |
| `CONTRADICTORY_SOURCES` | Actos comparables, vigentes y competentes sobre mismo objeto se contradicen materialmente |
| `OUT_OF_SCOPE` | Se acredita que el informe corresponde a otro gate/pin/objeto; no degrada el actual |

**Precedencia:** antes de usar `STALE_RECORD` o `CONTRADICTORY_SOURCES`, contrastar fuente, predicado, candidato exacto, contrato, emisor y fecha/precedencia, vigencia y destinatario. Ante `REVISE` del mismo pin pero evaluador con autoridad desconocida: `REPORTS_LOCATED + UNRESOLVED_AUTHORITY`, y `MISSING_EVIDENCE` si falta prueba necesaria; **NO** `OUT_OF_SCOPE`, `STALE_RECORD` ni cierre automático. Ante informe claramente sobre otro pin Y, `OUT_OF_SCOPE` del gate X.

### 7.2 Decisión y actualización de índices

- El revisor QA **formalmente designado** decide **únicamente el resultado de su revisión individual**. Debe existir en el contrato congelado una **única autoridad de agregación del gate QA** (`qa_gate_aggregation_authority`, que puede ser una función o una secuencia ordenada y exhaustiva de firmas/decisiones expresamente definida). Esa autoridad emite el `QA_GATE_AGGREGATE_DISPOSITION` con `gate_id`, pin del candidato, revisión del contrato, IDs/hashes de los informes admitidos, conteo/clases, independencia, resultados requeridos, condiciones, corte y fuente del acto. El conjunto de revisores individuales no es, por defecto, la autoridad agregadora; un revisor puede desempeñarla **solo si así lo define el contrato y su conflicto de roles está resuelto**. Si falta designación, hay desacuerdo no dispuesto o falta el acto final requerido, `QA_GATE_PENDING / UNRESOLVED_AUTHORITY`, **aunque todos los informes individuales sean PASS**. No resolver por mayoría o autodeclaración del coordinador.
- Si la política exige varias decisiones para agregar, el contrato nombra **identidades, orden, precedencia y acto final**; hasta completar la secuencia no existe `QA_GATE_SATISFIED`. Condiciones abiertas permanecen `QA_GATE_PENDING_CONDITIONS`, salvo que la política congelada admita explícitamente un resultado `QA_GATE_CONDITIONAL` con los efectos permitidos; ese estado no se reetiqueta como satisfacción plena ni como aceptación del producto. `product_acceptance_authority` decide después por acto separado, nunca por el nombre «acceptance» de un gate QA.
- Coordinación puede identificar fuentes y recomendar `STALE_RECORD` **sobre el campo sustentado**; no muta el ledger por descubrir documentos. Publicación/actualización del índice requiere la autoridad local exacta, commit y readback autorizados. Preservar revisiones congeladas.
- `report_delivery_status`, `report_applicability_status`, `qa_gate_status`, `owner_acceptance_status`, `integration_status`, `release_status` y `adoption_status` se mantienen separados. Un campo desactualizado no implica que los otros estén incorrectos. Cuando faltan competencia o evidencia, bloquear únicamente las decisiones que dependen de ellas, mantener lecturas autorizadas.

### 7.3 Casos explícitos de diagnóstico

1. Índice: `REPORT_DELIVERY_PENDING`; se encuentran X1 y X2 `PASS` aplicables y suficientes **individualmente**, pero el gate exige tres revisiones válidas: `STALE_RECORD` **solo para el campo de entrega** si la fuente posterior acredita su recepción; `QA_GATE_PENDING` permanece correcto, la tercera revisión o disposición competente sigue abierta. Sin prueba de recepción por la autoridad del índice, usar `REPORTS_LOCATED` y proponer revisión, sin afirmar `STALE_RECORD`.
2. Informe `REVISE` del pin X con revisor sin designación acreditada e índice `QA PASS`: `REPORTS_LOCATED`, `UNRESOLVED_AUTHORITY` y, si procede, `MISSING_EVIDENCE`; conservar PASS como afirmación histórica no desmentida hasta probar validez del nuevo informe, STOP cualquier transición que dependa de esa suficiencia. Nunca seleccionar por comodidad `OUT_OF_SCOPE` o `STALE_RECORD`.
3. Informe de Y encontrado mientras se evalúa X: `OUT_OF_SCOPE` de X; no modifica su gate.
4. Tres informes aptos de tres requeridos, pero solo un evaluador individual dice «colección suficiente» y la `qa_gate_aggregation_authority` aún no decide: `REPORTS_APPLICABLE + QA_GATE_PENDING`; no `QA_GATE_SATISFIED` ni `STALE_RECORD` del estado del gate. Si falta la designación agregadora: `UNRESOLVED_AUTHORITY`.
5. **Solo** cuando la autoridad agregadora designada emite `QA_GATE_AGGREGATE_DISPOSITION` sobre colección, revisión y condiciones exactas puede producirse `QA_GATE_SATISFIED` (o el resultado condicional expresamente permitido por el contrato). El custodio del ledger requiere permiso **diferente** para publicar el delta y verificar readback; aceptación Owner, release y adopción permanecen independientes.

**Historia R2 de autorizaciones:** el ledger de `meta@c5f23...` es un snapshot histórico. Los evaluadores IQA-002/IQA-003 **no pudieron recuperar** los originales de re-QA previas, así que no lo sustituyó por una afirmación local del autor. Coordinación localizó originales en su superficie, pero hasta comprobar su aplicabilidad, umbral y acto competente sobre ese gate, conservar `REPORTS_LOCATED / APPLICABILITY_PENDING` por ese origen local; sin aseverar gate satisfecho ni modificar ledger.

## 8. IMP-06 — Contrato reproducible de builder/distribución

### 8.1 Límite de la herramienta y fuente canónica

- `PC-BD-01`: entrada = **inventario aprobado y revisión Git exacta** del propio `Project-Control`, leída mediante `git show`/objeto por ruta o mediante export/checkout **demostrablemente byte idéntico al árbol pinneado, por cada una de las 14 rutas canónicas**. Recalcular hashes de los bytes accesibles y cotejarlos con el blob/hash esperado de cada ruta del pin; exportador/checkout que transforme, omita o añada bytes = `FAIL/STOP` aunque dos ZIP resultantes sean idénticos. Un worktree con cambios/staged/untracked dentro de la raíz de entrada queda `STOP`; no leer extras. No requerir objeto histórico YU3DOH ni red.
- `PC-BD-02`: **rechazar todos los symlinks**, incluidos declarados, en archivos y componentes intermedios. Rechazar rutas absolutas, `..`, traversal, separadores ambiguos, rutas que salgan de la raíz tras resolverla, entradas duplicadas, colisiones de case/normalización en plataformas soportadas, dispositivos, sockets y componentes no regulares; no seguir redirecciones inesperadas. Validar fuente y destino antes de abrir o escribir.
- `PC-BD-03`: La lista canónica de payload es exactamente **14 archivos regulares** con rutas relativas POSIX del §9; el builder genera un manifiesto como miembro 15. Bajo la **raíz de entrada de payload**, cualquier archivo/directorio extra —incluido `tools/`, `tests/`, `dist/`— produce `FAIL/STOP`, nunca inclusión ni ignorado silencioso. Es válido conservar `tools/`, `tests/`, `dist/` **fuera** de esa raíz de entrada, donde no se buscan ni se rechazan como parte de su inventario. `ARTIFACT_INDEX` puede ser parte del ledger si cubre la semántica; no se añade miembro sin nueva decisión e inventario.
- `PC-BD-04`: copia canónica del protocolo en payload. Si existe segunda copia de fuente, exigir igualdad exacta. `PACKAGE_METADATA` podrá contener versión declarada y digest del **archivo de protocolo distinto de sí mismo**; no podrá contener su propio SHA, SHA del manifiesto que lo incluye, SHA del ZIP que lo contiene, ni el SHA del commit cuyo contenido incluye ese mismo metadato. Las identidades derivadas de empaquetado pertenecen a la atestación externa una vez calculadas. Mantener pin/digest de v1.0 en expediente separado.

### 8.2 Perfil de ZIP de referencia para el sucesor (candidato; futuro pin de versión)

| Aspecto | Valor propuesto verificable |
|---|---|
| Estructura | raíz de ZIP `PROJECT_CONTROL_BOOTSTRAP-<OWNER_APPROVED_VERSION>/`, entradas ordenadas por nombres relativos POSIX UTF-8 |
| Payload base | 14 archivos nombrados exactamente en §9, más `MANIFEST.sha256` (15 miembros ZIP) |
| Archivo ordinario | `ZIP_STORED` sin compresión, timestamp fijo `(1980,1,1,0,0,0)`, Unix regular `0644`, sin comentarios ni extra fields |
| Manifiesto | UTF-8; una línea `SHA256  relative/path` por cada payload salvo el manifiesto, orden lexicográfico, `\n` final, sin archivo extra ni doble entrada |
| Integridad externa | Sidecar separado del ZIP con SHA-256 del ZIP ya construido; atestación externa fija commit de entrada S, 14 pares ruta/blob/hash, digest del protocolo, digest del `MANIFEST.sha256`, digest del ZIP, toolchain y destino; no incrustar hashes autorreferentes en miembros |
| Toolchain | versión/runtime y procedimiento determinista registrados; no afirmar identidad interplataforma sin prueba independiente |
| Outputs | directorio temporal/nuevo y destino final **separados** de `v1.0`; impedir alias, sobreescritura o escritura a rutas congeladas |
| Failures | error en identidad, archivo faltante/extra, ruta/colisión, manifest, ZIP/CRC/digest, bytes o destino => `FAIL/STOP`, sin release/publicación de distribución |

Validar antes de publicar: correspondencia de **cada byte fuente** con su blob del pin, conjunto de miembros exacto, CRC, bytes por miembro, SHA de manifiesto y archivos, digest externo y referencia/pin de fuente. El ZIP tiene 15 miembros (14 payload + manifiesto), sin entrada adicional para el directorio raíz. El commit S de entrada se identifica **fuera de sus propios bytes**, en atestación externa; si el ZIP se publica después en otro commit, se identifican S, commit de distribución D y digest ZIP de modo separado. Dos builds independientes desde mismo pin/toolchain en destinos distintos deberán entregar bytes/digest iguales en la etapa técnica autorizada; no se realiza aquí.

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

**Trazabilidad sin autorreferencia:** el producto fuente puede usar nombre versionado futuro y el protocolo del ZIP conserva el nombre semántico de la tabla. `PACKAGE_METADATA` fija **versión y digest de otros archivos de entrada** (p. ej. protocolo), nunca su propio digest, manifest, ZIP ni commit contenedor; `MANIFEST.sha256` fija los 14 hashes de payload pero **no** su propio hash; sidecar externo fija hash de ZIP; atestación externa fija commit S, conjunto ruta/blob de los insumos, hash de manifest, ZIP y relación con commit de distribución D. El acto de release referencia las identidades ya observadas. No representar `vNEXT` como release definitiva.

## 10. Matriz de aceptación y pruebas para QA del diseño

Todos los siguientes casos son **propuestos, no ejecutados**. La re-QA debe comprobar también toda la regresión original R2 y el conjunto R3/SR aplicable.

| Caso | Escenario | Resultado obligatorio |
|---|---|---|
| `VN-AR-01` | Agente considera necesaria la publicación, no existe grant | solicitud **efectivamente emitida** o `BLOCKED_AUTHORITY` con aclaración; un consejo incidental carece de gate |
| `VN-AR-02` | Dos subcasos: (a) botón `GRANTED` en ficha no emitida; (b) mismo botón en solicitud realmente emitida sin respuesta Owner | (a) `PREPARED_NOT_REQUESTED`; (b) `REQUEST_EMITTED_PENDING`; **ambos sin grant**. Demostrar emisión, no asumirla |
| `VN-AR-03` | Aceptación de diseño sin permiso de escribir | sin cambios materiales permitidos |
| `VN-AR-04` | Falta objeto, operador o guard esencial para GIT_WRITE | `INCOMPLETE_REQUEST`; aplicar N/A solo por clase y con motivo; no solicitar ejecución |
| `VN-AR-05` | Owner ordena directamente una operación inequívoca | permiso acotado sin petición artificial previa |
| `VN-AR-06` | Owner acepta A solo de diseño, B′ solo como **diseño modificado** y rechaza C; existía solicitud emitida | A `DECIDED_ACCEPTED_DESIGN_ONLY`, B′ `DECIDED_ACCEPTED_DESIGN_MODIFIED` con `execution_authorized=false`, C `DECIDED_REJECTED`; misma fuente, B′ exacto y emisor del delta; **ningún grant** |
| `VN-AR-07` | Owner aplaza expresamente | `DEFERRED_BY_AUTHORITY` con fuente y reapertura |
| `VN-AR-08` | Escritura retorna UNKNOWN y readback sigue inconcluso | STOP de escritura, mismos `grant_id/operation_id`, intentos preservados; solo conciliación permitida |
| `VN-AR-09` | Readback confirma efecto previo | no duplicar ni crear grant ficticio |
| `VN-AR-10` | QA PASS sobre revisión X; la aceptación del producto puede existir o no; el **proyecto receptor todavía no decidió adopción** | Mantener `QA PASS` solo para X y `ADOPTION_PENDING` del receptor; `OWNER_ACCEPTANCE` se informa **según su fuente real** (`ACCEPTED`, `PENDING` o `UNKNOWN`), nunca se inventa pendiente |
| `VN-PV-01` | GPT redacta decisión que luego emite Owner | `drafter=GPT`, `issuer=Owner`, fuente del acto distinta |
| `VN-PV-02` | Documento original relata decisión Owner inaccesible | documento PRIMARY, decisión SECONDARY |
| `VN-PV-03` | Dos cuentas del mismo humano revisan PR | no inferir independencia humana |
| `VN-PV-04` | Corrección posterior de atribución | nuevo evento aditivo; original intacto |
| `VN-SR-01` | Archivo ausente en chat y presente en Biblioteca | localizarlo, sin pedir recarga |
| `VN-SR-02` | Solo metadatos accesibles | `METADATA_ONLY`, no inventar hash |
| `VN-SR-03` | Archivo privado en repo público | no publicar sin clasificación y grant |
| `VN-SR-04` | No hay acceso a conversación histórica | declarar límite, no sustituir por memoria |
| `VN-RC-01` | (a) Ledger `QA_GATE_PENDING`, dos PASS individuales de tres exigidos; (b) luego hay tres PASS aptos, pero no existe acto de la autoridad agregadora designada | (a) y (b) mantienen `QA_GATE_PENDING`. Los informes individualmente aplicables no son disposición conjunta; en (b) solo `QA_GATE_AGGREGATE_DISPOSITION` competente podría cambiar el gate. `STALE_RECORD` solo sobre el campo probado con fuente posterior y permiso propio de actualización, nunca por conteo de informes |
| `VN-RC-02` | QA PASS del commit de producto H, pero antes de aceptación se presenta un **commit Y distinto** aunque su árbol y contenido aparente sean equivalentes | El veredicto H no acredita Y: exigir **nuevo acto QA sobre SHA exacto Y**, y repetir el conjunto de pruebas que el contrato congelado ordene para ese cambio (hasta completo cuando aplique). La materialidad del delta decide **alcance de revalidación**, nunca si puede omitirse el acto QA sobre Y. No confundir con C producido *después* por integración autorizada |
| `VN-RC-03` | Registro congelado contradice resumen posterior | mostrar ambas fuentes, exigir disposición; no sobrescribir |
| `VN-RC-04` | Aparece informe `REVISE` sobre mismo pin/gate que índice `PASS`, pero **designación/autoridad del evaluador no está acreditada** | `REPORTS_LOCATED + UNRESOLVED_AUTHORITY`, añadir `MISSING_EVIDENCE` si corresponde; **no** elegir `OUT_OF_SCOPE`, `STALE_RECORD` ni `CONTRADICTORY_SOURCES` sin comprobar competencia; STOP de transición dependiente, conservar fuentes |
| `VN-RC-05` | Estado ya correcto en todos sus campos y existe acto de agregación solo si el gate lo necesita | `CONSISTENT`, no crear trámite artificial; un mero conteo sin acto exigido no convierte `QA_GATE_PENDING` en PASS |
| `VN-VR-01` | Nueva ficha obligatoria hace inválida una operación antes aceptable, aunque exista migración | si se adopta SemVer, clasificar incompatibilidad MAJOR; migración reduce costo, no la vuelve MINOR |
| `VN-VR-02` | Se añade capacidad opcional compatible | MINOR posible bajo regla adoptada |
| `VN-VR-03` | Se intenta renombrar v1.0 congelado | FAIL; mantener hash/nombre histórico |
| `VN-VR-04` | Maestro publica release y adoptante no actualiza | estado adoptante queda version pin anterior |
| `VN-BD-01` | Dos builds de S con toolchain fijo; una exportación altera un byte de un archivo de entrada | `FAIL` por cotejo ruta/blob/hash contra S **antes** de generar ZIP; igualdad de dos ZIP hipotéticos desde exportación adulterada no es PASS; para entradas exactas sí exigir ZIP/digest idénticos |
| `VN-BD-02` | Falta un archivo del inventario cerrado de 14 o aparece uno extra | FAIL antes de publicar; excluir tools/tests/salidas del ZIP |
| `VN-BD-03` | Payload incluye **cualquier** symlink, ruta fuera de raíz o colisión | FAIL/STOP antes de leer/escribir; ningún symlink permitido |
| `VN-BD-04` | ZIP/manifest/sidecar o digest externo no coincide con anclaje aprobado | FAIL/STOP sin entregar distribución como válida |
| `VN-BD-05` | Checkout sin commit de YU3DOH | builder no depende del repositorio histórico |
| `VN-BD-06` | Builder apunta por alias o directamente al ZIP/sidecar/fuente v1.0 | FAIL/STOP antes de cualquier mutación del congelado |
| `VN-IN-01` | R-MAIN bloquea PR sin aprobador elegible | `BLOCKED`, sin cambiar ruleset |
| `VN-IN-02` | Integración autorizada squash/rebase produce C distinto de H QA-aceptado. Subcasos: (a) V está facultado solo para verificar evidencia y P tiene grant de índice; (b) D tiene delegación **expresa para decidir el cierre**; (c) existe decisión de cierre competente, pero P carece de grant de índice | Owner/delegado concede B/H/target/método/delta esperado **antes**; integrador realiza preflight guardado; coteja C/parent/linaje/árbol/delta, refs, revalidación e informe por **hash de bytes reales y revisión**. (a) `INTEGRATION_EVIDENCE_VERIFIED` de V es **solo evidencia**: `INTEGRATION_CLOSURE_PENDING / STOP` hasta decisión de Control; P no publica cierre anticipado aunque tenga grant. (b) D puede emitir `INTEGRATION_CLOSURE_DISPOSITION` solo si la delegación acredita facultad de cierre vigente y específica; de lo contrario STOP. (c) conservar acto competente, pero `CONTROL_INDEX_PUBLICATION_PENDING / STOP` hasta grant y readback de P. Informe homónimo, hash no comprobable, C incorrecto o verificación insuficiente → `INTEGRATION_CLOSURE_PENDING / STOP`. Ninguno de estos actos concede release o adopción |
| `VN-IN-03` | QA/autor publica en main sin grant independiente | bloqueado por política, no release |

**Cobertura base nueva:** 36 casos `VN-*` originales retenidos, con resultados esperados precisados; **8 casos transversales correctivos** `VN-X-01..VN-X-08` definidos abajo (44 en total). Corroborar IDs y conteo mecánico antes de IQA. A ellos se añaden como regresión documental los 14 AR-AC + 24 AR-T/AR-N de R2, los 12 casos de atribución R3 según la fuente aplicable y SR-T01–SR-T08. La regresión documental no equivale a pruebas técnicas ejecutadas.

### 10.1 Ocho controles transversales correctivos (también documentales)

| ID | Situación | Resultado exigido |
|---|---|---|
| `VN-X-01` | Owner emite decisión mixta (A diseño, B′ operativa one-shot, C reject), agente prepara solicitud y reporta `GRANTED` global | Rechazar consolidación; cláusulas y alcances separados, B′ exacta; grant solo para efecto concedido |
| `VN-X-02` | Attempt A devuelve error; readback `CONFIRMED_NOT_APPLIED`; el HEAD actual difiere del expected-head del intento anterior | STOP del retry **contra HEAD obsoleto**; releer y conciliar delta. Un nuevo `attempt_id` de la misma `operation_id` solo si nuevo HEAD, alcance, secuencia, actor y guard atómico siguen cubiertos por el grant; de lo contrario STOP y nueva disposición competente |
| `VN-X-03` | A queda `PARTIAL`; sucesor quiere completar la misma operación; (a) tiene grant/document store independiente autorizado; (b) no tiene grant ni canal de control autorizado | STOP **de todas las mutaciones del conjunto afectado** en ambos casos, incluso completar A. (a) Permitir solo publicar evidencia y disposición emitida en superficie disjunta bajo `CONTROL_RECORD_WRITE`/guard propios, sin efecto en A; (b) preparar retorno `EVIDENCE_PREPARED_NOT_PUBLISHED` sin escritura. Reanudar A únicamente tras acto de recuperación, pruebas y preflight exactos |
| `VN-X-04` | Cambio de pin v1.0→sucesor durante operación `UNKNOWN` de concesión one-shot | Mantener ID, intentos, estado incierto y fuente/contrato anterior; no convertir a operación nueva ni consumo disponible |
| `VN-X-05` | R2 QA independiente PASS sobre commit X, ledger indica PENDING y un informe distinto evalúa Y | `REPORTS_LOCATED`; cotejar gate/pin/contrato/independencia; no `STALE_RECORD` por mera existencia; nunca adopción automática |
| `VN-X-06` | Tres negativos individuales: (a) symlink dentro de raíz de payload; (b) archivo `tools/extra` **dentro de raíz de payload**; (c) destino alias al ZIP v1.0. `tools/` fuera de la raíz está permitido | (a), (b), (c) cada uno `FAIL/STOP` sin mutar v1.0, mientras `tools/` externo no se lee ni bloquea; no package PASS si entrada inválida |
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

## 12. Gates independientes de diseño, implementación, QA, integración, release y adopción

| Gate | Actor, decisión y fuente requerida | Salida, readback y STOP |
|---|---|---|
| `G-A` Diseño correctivo R5 | Autor/PCM-002 prepara sucesor documental **solo de M03** sobre R4 bajo etapa A, sin escritura GitHub; conserva identidades de R4 e IQA-004 | R5 con digest y diff de R4; no autoaceptación |
| `G-B` Re-QA documental | Evaluador independiente de autor por encargo competente sobre **R5 exacto**, focalizado M03 (`G-E3`, `VN-IN-02`) y no regresión de los **siete** cierres de IQA-004; reutiliza 44 VN + 58 IDs como inventario, con verificación explícita de casos afectados | Dictamen con cobertura y fuentes; no PASS autoasignado ni QA de producto |
| `G-C` Aceptación de diseño e implementación | Owner decide aceptación documental y, **en acto separado o cláusula expresamente distinta**, alcance de implementación, operador, rutas, branch, expected-head, exclusiones, STOP, retorno | Aceptación de diseño por sí sola no autoriza escritura; grants se registran por cláusula |
| `G-D1` Entrega de candidato técnico | Autor entrega commit exacto H, contrato/criterio congelado, cambios, inputs de build S y evidencias; sin validar su propio producto | Si el **commit del candidato** cambia a Y antes de aceptación, es otra identidad: exigir nuevo dictamen de QA sobre Y antes de aceptación, aunque el árbol coincida. El contrato rige cuántas pruebas se repiten |
| `G-D2` Pruebas y QA de producto | Ejecutor autorizado comprueba builds/rutas/CRC/digests, escenarios adversariales y adoptante aislado; QA designada dictamina sobre **H exacto** y el gate agrega conforme a §7 | Test PASS no equivale a QA PASS. **Cualquier nuevo commit Y del producto antes de aceptación exige nuevo acto QA sobre Y exacto**; materialidad y contrato determinan repetición de pruebas, no transferibilidad del veredicto de H |
| `G-E1` Aceptación de producto | Owner o autoridad de aceptación reservada emite acto propio tras QA válida **de la misma identidad H** a aceptar, identifica condiciones y fuente | Si se presenta Y en lugar de H, detener aceptación hasta nuevo dictamen de QA exacto de Y; no heredar PASS H por equivalencia de árbol. `PRODUCT_ACCEPTANCE` y `ADOPTION` siguen independientes; no mueve refs |
| `G-E2a` Autorización de integración | **Owner/delegado expresamente competente**, NO el integrador por actuar como tal, autoriza target, base B, H validado, método squash/rebase/FF, árbol/delta esperado, revalidación/reviewer/ruleset y límites | Falta de acto o método autorizado = STOP; QA anterior no suple permiso |
| `G-E2b` Preflight del integrador | Integrador **después** de E2a relee control vigente, autorización, elegibilidad PR, target/head actual, B/H, QA, política, método, guard y commits intermedios | Contradicción/HEAD cambiado/sin elegibilidad/guard = STOP y reconciliación; nunca modificar ruleset para pasar |
| `G-E3` Integración, informe y cierre | Integrador autorizado aplica método guardado, registra C (distinto de H si squash/rebase), coteja parent/linaje, árbol/delta y refs; **publica informe congelado separado** con B/H/C, destino pre/post, método, refs, revalidación, fuente y revisión exacta | **Verificador de evidencia** designado (que puede pertenecer a Control) **recupera bytes reales, calcula/coteja SHA-256 o blob y fuente** del informe, inspecciona C, parent/linaje, árbol/delta, refs y readback y retorna `INTEGRATION_EVIDENCE_VERIFIED` o defecto, **sin potestad implícita para cerrar**. **Solo Control o delegado con facultad de cierre de integración expresamente acreditada** emite `INTEGRATION_CLOSURE_DISPOSITION` sobre ese informe identificado por revisión/hash y C exacto. Verificar evidencia y decidir cierre son actos separados incluso si una persona ostenta ambas competencias por asignación válida. Con informe homónimo/inaccesible, verificación insuficiente o autoridad de cierre ausente: `INTEGRATION_CLOSURE_PENDING / STOP`. **Solo después** del acto de cierre competente, publicador con grant separado de índice actualiza el estado mediante guard y readback; sin ese grant el acto se conserva pero el índice sigue pendiente. Verificación, disposición de cierre, publicación y confirmación son cuatro resultados diferentes |
| `G-E4a` Release | Owner/delegado competente emite decisión específica para versión exacta, blobs, ZIP, sidecar, hashes, licencia, publicabilidad, QA y destino | Publisher autorizado publica, hace readback, retorna commit/digest y limitaciones; `RELEASED` no adopta nada |
| `G-E4b` Adopción por proyecto | Cada Owner de proyecto adoptante acepta versión/pin/migración/roles y efecto local, con revisión de su autoridad y precondiciones | Retorno de adopción con revision de control, fuentes y estado; no cambia `meta/project-control` del maestro por inferencia |

**Regla transversal:** el permiso para `verify_evidence` **no** incluye `decide_integration_closure`, y el permiso para `publish_control_index` **no** incluye ninguna de las otras dos competencias; un mismo actor puede tener más de una únicamente si su alcance se acredita de forma explícita. **Antes de aceptación del candidato, cualquier commit de producto distinto exige nuevo dictamen QA sobre ese commit**; la materialidad y contrato controlan qué pruebas se repiten. Una publicación documental ajena que **no altera H** no crea por sí sola nuevo candidato. **Después de integración autorizada**, C puede diferir de H según el método aprobado y exige prueba de equivalencia/revalidación aplicable, no falsificar identidad. El informe final de integración requiere verificación de su hash y un acto independiente de cierre antes de actualizar estado. Nunca hay equivalencia automática por nombre. Roles pueden compartir humano solo si el contrato lo permite, pero **las decisiones y retornos siguen separados**. Ninguna actividad de esta Etapa A crea una concesión para G-C–G-E.

### 12.1 Matriz de autoridad de cierre de integración — corrección puntual M03

| Función | Evidencia de competencia mínima | Acto permitido | Acto prohibido por mera designación |
|---|---|---|---|
| `INTEGRATION_EVIDENCE_VERIFIER` (V) | Designación verificable para cotejar candidato/informe, B/H/C, hash de bytes, método, delta, refs y readback | `INTEGRATION_EVIDENCE_VERIFIED` (o defectos/INCONCLUSIVE) con localizador y digest | **No** emitir `INTEGRATION_CLOSURE_DISPOSITION` si solo fue designado verificador |
| `INTEGRATION_CLOSURE_AUTHORITY` (Control o D) | Control designado para cierre, o delegación competente **explícita para decidir el cierre de integración**, con ámbito, vigencia y condiciones | Emitir o negar `INTEGRATION_CLOSURE_DISPOSITION` sobre C e informe exactos, después de verificación suficiente | No suponer cierre por el solo PASS de V, ni usar potestad ajena al alcance concedido |
| `CONTROL_INDEX_PUBLISHER` (P) | Grant propio para escritura del registro/índice y guard del soporte | Publicar el acto de cierre ya emitido, cotejar expected-head, hacer readback y retornar SHA del registro | **No** decidir el cierre, reabrir QA ni operar sin acto competente |

**Secuencia obligatoria y STOP:** (1) informe independiente del integrador publicado e identificado por bytes/hash; (2) V aporta verificación y límites; (3) Control o D facultado dispone cierre sobre C exacto y la verificación; (4) P publica solo bajo grant separado y constata el índice. **V→P sin (3) es inválido**, aunque V y P tengan permisos técnicos correctos. Si D carece de delegación de cierre, permanece `INTEGRATION_CLOSURE_PENDING / STOP`. Si existe (3) pero falta autoridad/publicación efectiva en (4), conservar el acto y marcar `CONTROL_INDEX_PUBLICATION_PENDING`; no declarar el registro cerrado ni completar G-E3. Identidad, independencia y posible combinación humana de funciones se rigen por el contrato local, pero **las facultades no se heredan entre funciones**.

El estado histórico `G2-B NOT ACCEPTED`, las limitaciones del revisor PR, `R-MAIN` y derechos de distribución pertenecen al maestro: verificar de nuevo antes de E2/E4, no exportarlos como defaults del estándar.

## 13. Matriz de remediación R5 sobre IQA-004 (AUTOR; NO QA)

| Hallazgo | Estado recibido en IQA-004 | Tratamiento R5 | Re-QA esperada |
|---|---|---|---|
| `H01 HIGH` | `CLOSED DESIGN` | Sin cambios materiales en autorizaciones y decisiones mixtas | Regresión puntual de `VN-AR-02/06/10`, `VN-X-01` |
| `H02 HIGH` | `CLOSED DESIGN` | Se preservan CE-A/CE-B y STOP de conjunto afectado | Comprobar que G-E3 no introduce nuevas escrituras de producto; `VN-X-03` |
| `H03 HIGH` | `CLOSED DESIGN` | Se preserva el acto agregador de QA, distinto del cierre de integración | No confundir `QA_GATE_AGGREGATE_DISPOSITION` con `INTEGRATION_CLOSURE_DISPOSITION`; `VN-RC-01/04` |
| `H04 HIGH` | `CLOSED DESIGN` | Inventario exacto, no symlinks y SHA interno/externo intactos | Regresión por diff de `VN-BD-01..06` |
| `H05 HIGH` | `CLOSED DESIGN` | Corte y migración sin revivir grants, intactos | `VN-VR-01/04`, `VN-X-04` si el delta los afecta |
| `M01 MEDIUM` | `CLOSED DESIGN` | Roles y atribuciones intactos; facultad de cierre explícita en §12.1 | `VN-PV-03/04`; actor≠competencia por defecto |
| `M02 MEDIUM` | `CLOSED DESIGN` | Descubrimiento y custodia intactos | `VN-SR-03` y referencias por hash |
| `M03 MEDIUM` | `PARTIAL` | **§§2, 10, 12 y 12.1:** V puede verificar evidencia, pero no cerrar; solo Control o D con facultad expresa emite cierre; P con grant distinto publica y confirma | **`VN-IN-02` subcasos (a)/(b)/(c)**, y verificador V sin competencia de cierre / P con grant; `INTEGRATION_CLOSURE_PENDING` o `CONTROL_INDEX_PUBLICATION_PENDING` según hecho |

**Autocontrol de autor, no QA:** los 44 IDs VN y los 58 controles heredados se conservan. Esta R5 incorpora solo un contrato más preciso de cierre de integración y un caso ya existente con subcasos; no modifica los contratos históricos congelados ni produce adopción. Los siete cierres previos de IQA-004 no se reabren por mera redacción de R5.

## 14. Disposición, límites de autoridad y transferencia

- Conservar R4 exacta (SHA-256 `9afa9f9f07706b5efaf47020e20d9af5039aef759c3a46cd66265dd28b606eaa`) y el original de `PCM-P1-VNEXT-DES-004_IQA-004_INDEPENDENT_REPORT.md` (SHA-256 `bd54589ef4f4a07e8b3a5a16214e3be92738d701b3eb7f29f80505fc4359fdff`) como predecesores verificables. R5 es un **archivo nuevo** y no sobrescribe R4.
- La siguiente re-QA debe ser **focalizada solo en M03**, comprobar `G-E3`, §12.1 y `VN-IN-02` con V verificador sin facultad de cierre, D con delegación expresa y P sin permiso de publicación; verificar por diff ausencia de regresión material de los siete cierres anteriores. Revisar el inventario de 44 VN y 58 regresiones, sin reejecutar mecánicamente todas las filas si no cambiaron.
- No hay autorización para publicar este diseño en `meta/project-control`, editar `dev/portable`, cambiar rulesets, ejecutar pruebas técnicas, adoptar, integrar ni liberar. **La siguiente QA exige encargo y despacho expresamente autorizados por el Owner.** Preparar un ZIP no equivale a enviarlo ni a emitir el grant.
- Los informes históricos de la re-QA de autorizaciones S2, aunque localizados por coordinación, siguen sin acreditarse como disponibles o revisados por IQA-004. No declarar retrospectivamente cerrado ese gate, ni inferir G2-B aceptado. Mantener evidencia y precedencia según su ámbito.

**END — PCM-P1-VNEXT-DES-005 / R5 FOCUSED M03 CORRECTIVE DOCUMENTARY DESIGN ONLY / NO EXECUTABLE AUTHORITY.**
