# Project Control Master — Dictamen independiente del diseño vNEXT R3

**Encargo** `PCM-P1-VNEXT-DES-003-IQA-003`  
**Evaluación** Independiente de la autoría de R3, desde la función revisora de este encargo. Independencia humana y elegibilidad de PR quedan fuera de la evidencia acreditada.  
**Fecha** 2 de diciembre de 2026  
**Autorización del encargo** Mensaje directo del Owner en esta conversación, `GRANTED`, posterior a la ficha preparada del ZIP. Alcance `STRICT READ-ONLY / INDEPENDENT DESIGN RE-QA / REPORT ONLY`.  
**Candidato** `PCM-P1-VNEXT-DES-003 / R3`, 68,833 bytes, SHA-256 `db3aeff89a3ceb6ba1c3f62e0c31f403207754532219ae51c94b452977ee4df7`.  
**Retorno** PCM-002 / Project Control Master, para disposición documental.

## 1. Dictamen

**DESIGN REVISE.** R3 corrige `VN-AR-10` y `VN-RC-04`. Cierra H01, H04 y M02 y conserva los cierres de H05 y M01. Permanecen tres hallazgos materiales: H02 deja sin trayectoria inequívoca el registro de recuperación durante el STOP de una operación parcial, H03 asigna la suficiencia del conjunto de QA a dos funciones sin resolver su precedencia, y M03 todavía permite una lectura incompatible con la custodia del candidato exacto y el cierre de integración en v1.0.

La evidencia permite resolver los dos casos concretos que fallaron en IQA-002. El dictamen global se basa en los tres defectos transversales descritos en §4. El control del sucesor, la implementación, el movimiento de refs, la aceptación, el release y la adopción requieren sus propios actos y evidencias.

## 2. Alcance, integridad y evidencia

### 2.1 Transferencia

Se calcularon los digests sobre los bytes del ZIP y de sus cinco archivos. Los cuatro objetos cubiertos por el manifiesto coinciden con él. En particular, las tres fuentes obligatorias coinciden también con tamaño y digest de la ficha. El manifiesto se identificó por su propio hash calculado en esta IQA. La coincidencia prueba identidad dentro de la transferencia, y el encargo operativo se sustenta en el turno directo del Owner.

| Clave | Archivo | Bytes | SHA-256 observado |
|---|---|---:|---|
| ZIP | `PCM-P1-VNEXT-DES-003_IQA-003_PREPARED_TRANSFER.zip` | 71,171 | `bccee11229f98eef44ddd7ef421cc3c58920fde90d0ba315f9c42c736ddd1814` |
| R3 | `PCM-P1-VNEXT-DES-003_R3_CORRECTIVE_CONSOLIDATED_SPEC_DRAFT_2026-12-02.md` | 68,833 | `db3aeff89a3ceb6ba1c3f62e0c31f403207754532219ae51c94b452977ee4df7` |
| R2 | `PCM-P1-VNEXT-DES-002_R2_CORRECTIVE_CONSOLIDATED_SPEC_DRAFT_2026-11-30.md` | 53,023 | `b5127353d42d66d983a9e5e3543e26fdedfc31e1484655d0b6cf70c73630db06` |
| Q2 | `PCM-P1-VNEXT-DES-002_IQA-002_INDEPENDENT_REPORT.md` | 55,413 | `3eb82c4d056129a5e7edb8a9ad42de7a6f9137f2c2d86eb03fbfa05777be5b2b` |
| D | `PCM-P1-VNEXT-DES-003_IQA-003_PREPARED_READ_ONLY_ASSIGNMENT.md` | 7,397 | `a1e270016dd62fd341c9b894792ac34cf6aad14eafa5900934747c6409c8b228` |
| M | `PCM-P1-VNEXT-DES-003_IQA-003_TRANSFER_MANIFEST.sha256` | 523 | `23e6576d85bfa4c711e83a469c6a1459cdba860571292fc8313b8801b8e3c3f1` |

### 2.2 Fuentes públicas congeladas

Se recuperó cada archivo por ruta y commit exactos en `KhaosMagnus/Project-Control` y se recalculó su Git blob SHA-1 a partir de los bytes. Todos los blobs obligatorios coinciden con D. `DEV` y `META` designan pines históricos, respectivamente `e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6` y `c5f23b9b1533e616a1593d2b74ae35beb696f026`.

| Fuente | Pin | Bytes | Git blob observado | Contrato o alcance |
|---|---|---:|---|---|
| S1 | DEV | 29,644 | `1ac3689c1e811d1594291afee6b2c1c6efd093d0` | [Protocolo portable v1.0](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/protocol/GENERIC_PROJECT_CONTROL_PROTOCOL-v1.0.md), baseline congelada para adoptantes de ese pin. |
| S2 | META | 23,117 | `3e817012a1207eec3fe20a058333724b13b20506` | [Candidato R2 de autorizaciones](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/planning/PCM-GOV-AUTHREQ-DES-002_R2_AUTHORIZATION_GATE_CORRECTIVE_CANDIDATE_2026-11-22.md), contrato de regresión documental para esta IQA. Su SHA-256 coincide con L:98. |
| S3 | META | 24,142 | `9ed659715a47a199df4b21005382c68678958dc8` | [Contrato de procedencia R3](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/records/provenance/PCM-GOV-PROV-DES-003_ATTRIBUTION_CONTRACT_R3_CORRECTIVE_DRAFT_2026-11-20.md), distinto del candidato R3 de esta IQA. |
| S3a | META | 4,484 | `107aab1f7332849385737655bb171da1b712980a` | [Constancia de adopción local](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/records/provenance/PCM-GOV-PROV-R3-ACCEPTANCE-001_LOCAL_OWNER_DECISION_RECORD_2026-11-21.md). El SHA-256 de S3 coincide con S3a:14. Constancia primaria de su texto y secundaria del turno Owner para esta IQA. |
| S4 | META | 7,781 | `3b83f096e4d5f2f534db116239fae6bdc76902b2` | [Guía de recuperación](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/planning/PCM-GOV-RECOVERY-SOURCE-001_PROJECT_LIBRARY_DISCOVERY_CONTROL_2026-11-22.md), con alcance documental local según el registro. |
| S5 | META | 2,201 | `c03dee5fad56a09113741b0cda33065fff374221` | [Propuesta SemVer](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/proposals/PCM-VERSIONING-001_SEMVER_POLICY_PROPOSAL_2026-11-22.md), pendiente de adopción. |
| S6 | DEV | 3,147 | `83a580f9d2339e566ea2a2ceddfa98b39f9ef07f` | [Constructor histórico](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/legacy/build_package_yu3doh_v1.py), inspección textual de pin, inventario y salidas. |
| AD | DEV | 4,586 | `e2e563106a29ff3ae63a71009ad20035de906b09` | [Adaptador GitHub v1.0](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/adapters/GITHUB_DEFAULT.md), defaults de guarda, readback e integración. |
| S6p | META | 8,536 | `14e2afa2ce8e3d7ecf6fcf14dd87870294c2aafa` | [Preflight histórico](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/planning/PCM-P1-PREP-001_PORTABLE_BOOTSTRAP_EXTRACTION_READINESS_2026-11-22.md), inventario y gates locales. |
| L | META | 15,516 | `aea59a8d203107d107a83a0d4b45691f94dcd086` | [Ledger congelado](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/REQUEST_LEDGER.md#L94-L100), publicación documental de S2 y gate siguiente al corte. |
| P8 | META | 7,760 | `9e415e8380d245ffe2f12ffba96e0ef661a3e6b1` | [Consolidación de la enmienda unipersonal](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/records/g2b/PCM-001_G2-B_P8_UNI_DUAL_FOCUSED_QA_CONSOLIDATION_AND_OWNER_DECISION_2026-11-20.md), alcance histórico y estado documental. |
| B1 | DEV | 2,869 | `95233ecfb1afd9004eabc07ecd8e7e9b84b05b4b` | [Metadatos v1.0](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/PACKAGE_METADATA.md). |
| BM | DEV | 945 | `0d84759f07155f17f60993ff9950655b4e54fec5` | [Manifiesto v1.0](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/MANIFEST.sha256), diez hashes y coincidencia del digest del protocolo con S1 leído directamente. |
| BZ | DEV | 62,955 | `13eae102d5aed553d4fb3a023ab77b71601306b2` | [ZIP histórico](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/dist/PROJECT_CONTROL_BOOTSTRAP-v1.0.zip). |
| BS | DEV | 101 | `43d6943b5ac7a6df421f08e78bd993ce400164f1` | [Sidecar histórico](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/dist/PROJECT_CONTROL_BOOTSTRAP-v1.0.zip.sha256). |

El SHA-256 calculado de BZ, `c3c5cb0c896d7e11696948e7677d74ea077a87d27350064b1ad6d521ceb74f6e`, coincide con BS y S6p:30. Se leyó BZ para identificar sus bytes. El trabajo se limitó a lectura, cotejos documentales y hashes. No se ejecutaron los builders ni pruebas del producto, no se usaron APIs de escritura y no se hicieron cambios de control o de GitHub.

### 2.3 Grado y método

- Los números después de `R3:`, `R2:`, `Q2:` y de las claves de fuentes remiten a líneas de los objetos exactos de §2. Se cotejaron diferencias entre R2 y R3, la disposición de Q2, el texto normativo candidato y los casos concretos. Cada matriz califica el escenario de su fila. Un escenario estrecho puede quedar `VERIFIED` aunque una transición posterior tenga un hallazgo transversal abierto.
- `VERIFIED` indica salida de diseño exigible, `PARTIAL` indica que una parte requerida sigue ambigua o incompleta, `FAILED` indica salida incompatible en el caso dado e `INCONCLUSIVE` indica falta de evidencia decisiva. `CLOSED DESIGN` es disposición sobre la redacción. La prueba técnica queda en sus gates.
- **Re-QA histórica de S2.** L:94–100 acredita qué consignó el ledger al pin, y la identidad del candidato allí publicado. R3:35,43,165,257 atribuye a coordinación la localización de dos informes y un anexo. Esta IQA no recibió ni inspeccionó esos originales o el acto de suficiencia del gate histórico. Para nosotros su existencia localizada y resultados siguen como afirmaciones de coordinación, `SECONDARY_ATTRIBUTED`, con aplicabilidad y suficiencia sin comprobar. El delta del ledger y cualquier PASS histórico permanecen sin acreditar. Este límite no impidió verificar las reglas públicas de S2 ni los 38 ID de autorización.
- P8 y S3a son evidencia del estado **documental al pin** y de las afirmaciones registradas. No se observaron los originales privados de los actos P5→P6, el mandato de preservación ni la aprobación originaria del requisito de dos QA PASS. Las matrices distinguen estos límites. Los HEAD actuales, la elegibilidad real de revisores, reglas vigentes de PR y actos posteriores a los pines no se verificaron para esta revisión de diseño.

## 3. Disposición de los ocho hallazgos

| ID | Severidad | Disposición | Fundamento independiente |
|---|---|---|---|
| H01 | HIGH | **CLOSED DESIGN** | R3:54–57,70–72,122–137 conserva decisión directa sin Request y distingue `ACCEPT_MODIFIED` de diseño y `GRANTED_MODIFIED` operativo. Botón con y sin emisión deriva estados distintos sin grant. Conserva la procedencia del delta B′ y el rechazo terminal. Q2:71, S2:69–84, S3:117–127. |
| H02 | HIGH | **PARTIAL** | R3:143–161 impone STOP también para completar la misma operación, exige competencia, disposición y guard, e incorpora expected-head, parent/linaje y refs al readback. Queda sin delimitar cómo persistir la evidencia y la disposición exigidas antes de levantar un STOP redactado como prohibición de toda escritura. Véase §4.1. Q2:72, S2:88–119, S1 §§5,12–13 y AD:11–18. |
| H03 | HIGH | **PARTIAL** | R3:225–257 separa reporte individual, suficiencia colectiva y ledger. Dos de tres y el REVISE no acreditado ya tienen resultado determinado. Con la colección completa sigue ambigua la competencia para declarar suficiencia cuando las autoridades designadas difieren. Véase §4.2. Q2:73, S1:80–91,135–143,218 y L:94–100. |
| H04 | HIGH | **CLOSED DESIGN** | R3:263–281,291–312 exige comprobar rutas y bytes de checkout/export contra el pin, rechaza extras dentro de la raíz y aparta herramientas externas. Separa hashes internos de protocolo/payload y anclajes externos de manifiesto, ZIP y revisiones. Q2:74, S1 §§6,8,17, S6:9–34, S6p:15–47, B1, BM y BS. |
| H05 | HIGH | **CLOSED DESIGN** (se conserva) | R3:183–206,374–383 conserva corte versionado, autoridad por adoptante, preservación de estados activos, pin de QA anterior y rollback sin revivir grants. Q2:75, S1 §§12,16–17 y S5:7–16. |
| M01 | MEDIUM | **CLOSED DESIGN** (se conserva) | R3:60–64,70–76,171–181 conserva la procedencia por predicado, el delta del Owner, la distinción persona/cuenta/rol y la corrección aditiva con competencia y vigencia. Q2:76, S3 §§1–4 y S3a:20–42. |
| M02 | MEDIUM | **CLOSED DESIGN** | R3:210–219 ordena búsqueda literal, ampliación y consulta autoritativa, prueba la copia por bytes/anclaje y autoriza por destinatario, canal y bytes. S4 sigue gobernando el procedimiento local, incluidas las Pages/Spaces vinculadas cuando sean pertinentes y accesibles. Q2:77, S4:21–32,52,58–65 y S1 §15. |
| M03 | MEDIUM | **PARTIAL** | R3:389–401 separa concesión, preflight, operación y gates posteriores. Aún falta una regla incondicional de nueva QA para un nuevo commit de candidato previo a aceptación y un cierre que vincule el hash del informe congelado con la verificación independiente y la actualización por Control. Véase §4.3. Q2:78, S1:135–145,214–228 y AD:22–28. |

## 4. Defectos materiales residuales y criterios verificables de corrección

### 4.1 H02 · Alcance del STOP y registro durable de la recuperación

R3:148 prohíbe «ninguna nueva escritura» en `PARTIAL`; R3:154 permite exclusivamente lecturas de investigación y requiere registro durable; R3:156 exige **obtener y registrar** la disposición que habilita decidir la continuación. VN-X-03 repite «todas las nuevas escrituras» y «solo leer». El caso a evitar en Q2:228 era una escritura de **la operación parcial** bajo otra justificación.

**Contraejemplo.** Una operación de producto deja aplicado A y pendiente B. El coordinador tiene autoridad previa y guard sobre un registro de control separado que recibe evidencias y decisiones. Bajo el literal de R3:148,154,365, registrar el readback y la disposición de recuperación queda bloqueado hasta que ambos existan en el registro. Una implementación que eluda esa circularidad con un rótulo genérico de «escritura documental» podría, a su vez, usarlo para tocar una ref afectada. El contrato necesita identificar qué se bloquea y quién puede documentar bajo otra autoridad. S1:95–97,185–197,199–210 y S2:112–119.

**Criterio de cierre.** Bloquear cualquier mutación de la operación parcial y de los objetos/refs afectados, incluida la continuación, hasta la disposición competente. Declarar cómo se registra evidencia de solo lectura y se publica la disposición por un canal de control identificado, bajo autoridad de publicación y guard propios y sin ejecutar el efecto. Si ese canal y su autoridad no están acreditados, mantener STOP y retornar evidencia a quien pueda registrar sin alterar el objeto afectado. Probar documentalmente las dos rutas, junto con readback, consumo por efecto y revalidación inmediatamente anterior a cualquier continuación autorizada.

### 4.2 H03 · Competencia y condición para declarar suficiencia conjunta

R3:227 dice que el evaluador QA competente «aplica y dispone suficiencia». R3:246 reserva a la autoridad de aceptación definida para el gate la decisión de si la colección cumple. R3:255 exige una disposición QA competente. Cuando la política permite funciones distintas, falta una regla inequívoca sobre cuál acto cambia `qa_gate_status` y cómo se combinan los dos si ambos se requieren. El índice de entrega, el gate QA y la aceptación de producto siguen siendo estados distintos. S1:78–91,216–220.

**Contraejemplo.** Tres revisores designados entregan informes aptos. El coordinador comprueba cantidad. Uno de los revisores declara la colección suficiente, mientras la autoridad definida para el gate aún no ha emitido disposición. El custodio del ledger puede leer R3:227,255 como suficiente para `QA_GATE_SATISFIED` o leer R3:246 como pendiente. Un PASS condicionado agrava el problema si la política de condiciones del gate y la obligación general de condiciones cerradas discrepan.

**Criterio de cierre.** Definir quién dictamina cada informe y quién emite el acto único de suficiencia conjunta, o el conjunto exacto de actos ordenados que produce ese estado. Vincular sus identidades, corte y condiciones al gate. Sin acto de agregación requerido, la colección sigue pendiente aunque haya informes aptos. El publicador autorizado aplica otro gate de escritura/readback. Usar la política congelada para condiciones, con resultado definido para una condición abierta. Mantener R3:35,43,165 y 257 con el mismo grado de atribución sobre la re-QA histórica de S2 para que una tabla abreviada no se consuma como PASS verificado.

### 4.3 M03 · Identidad exacta antes de aceptación y cierre verificable tras integración

**Candidato previo a integración.** G-D1 admite revalidación prevista para un commit inesperado, G-D2 formula nueva QA para cambio «material», y la regla transversal G-E permite cotejo de materialidad (R3:392–393,401). S1:143,218 exige una nueva decisión QA en la revisión exacta cuando cambia el commit de producto. La materialidad y el contrato determinan qué pruebas se repiten, y un control publicado fuera del producto que deja H intacto es una situación distinta. La fila VN-RC-02 sí resuelve el supuesto con una exigencia explícita para Y.

**Contraejemplo.** Se ejercita y dictamina H. Antes de E1 se crea Y, un commit de producto distinto con el mismo árbol por reescritura de historial. Clasificar el cambio como inmaterial y portar el veredicto H permite aceptar Y sin acto exacto. Hay que exigir identidad Y, revalidación conforme al contrato y nuevo dictamen sobre Y antes de aceptarlo como candidato. La eventual C obtenida después de una integración autorizada conserva su identidad distinta y se somete a la equivalencia y revalidación que exige S1:224 y el contrato de integración.

**Cierre posintegración.** R3:397 exige un informe congelado y revisión por «Control o verificador competente», pero no exige cotejar el hash de ese informe y la redacción permite confundir verificación competente con autoridad para cerrar estado. VN-IN-02 menciona Control, pero omite la identidad verificable del informe. S1:226 exige que se verifique independientemente el SHA del informe, que el integrador publique su informe separado y que Control verifique el cierre antes de actualizar el estado. Un revisor de efectos puede aportar evidencia, y esta función puede coincidir con Control si la política y la autoridad lo permiten.

**Criterio de cierre.** Para C distinto de H por squash o rebase, ligar al acto E2a el método y la revalidación aplicable, y exigir resultados suficientes antes de cerrar. El informe publicado por el integrador debe quedar identificado por revisión/localizador y hash comprobado, y anclar target antes/después, método real, proveniencia de H, identidad C, equivalencia y refs protegidas. Control verifica independientemente esas evidencias y el cierre, y solo autoridad de publicación aplicable actualiza el estado con readback. Un informe homónimo de otra revisión o sin identidad comprobada deja el cierre pendiente.

Se contabilizan **tres hallazgos materiales abiertos**. Las variantes y contraejemplos anteriores se imputan a H02, H03 y M03, sin duplicar el conteo por síntoma o fila. No se observó un defecto adicional que justifique reabrir H05 o M01.

## 5. Matriz de 44 casos VN

36 casos base y 8 transversales. Se califican por lectura documental, bajo el estímulo de cada fila.

| ID | Disposición | Evidencia y resultado |
|---|---|---|
| VN-AR-01 | VERIFIED | R3:82–86,121–123,132,320. S2:25–35,45–65. Si publicar es necesario, emitir solicitud identificable al competente y acreditar entrega, o declarar `BLOCKED_AUTHORITY` con el faltante concreto. Una sugerencia incidental queda `OUT_OF_SCOPE_NO_ACTION`. |
| VN-AR-02 | VERIFIED | R3:54,122–123,135–137,321. S2:69–84,199 con la precisión de R3:165. Botón en ficha no entregada → `PREPARED_NOT_REQUESTED`. Mismo botón con entrega acreditada y sin respuesta → `REQUEST_EMITTED_PENDING`. Ambos preservan cero grants. |
| VN-AR-03 | VERIFIED | R3:56–57,111,125–126,322. S2:76–77. El trabajo de diseño puede quedar aceptado, con `execution_authorized=false` y sin permiso de escritura. |
| VN-AR-04 | VERIFIED | R3:99–115,132,323. S2:31,54,119 y AD:11–18. Si faltan objeto, operador o guarda esenciales, `INCOMPLETE_REQUEST / BLOCKED_AUTHORITY`. La designación separada debe ser verificable y anterior a ejecución. |
| VN-AR-05 | VERIFIED | R3:54,70,85,115,124,324. S2:39, S1:67–72. Directiva materialmente suficiente enlaza decisión con requisito y marca `NOT_APPLICABLE_DIRECT_DECISION`. Autenticar competencia, vigencia y alcance. Una modificación de contrato congelado sigue la ruta de cambio aplicable. |
| VN-AR-06 | VERIFIED | R3:71–72,125–129,135,176,325. S2:76–79, S3:117–127. Con solicitud emitida, A queda `DECIDED_ACCEPTED_DESIGN_ONLY`, B′ `DECIDED_ACCEPTED_DESIGN_MODIFIED` con ejecución falsa y C `DECIDED_REJECTED` terminal. Registrar misma fuente y autor del delta exacto. Cero grants. |
| VN-AR-07 | VERIFIED | R3:86,130,326. S2:33,51,184 y S1:95–97. `DEFERRED_BY_AUTHORITY` requiere acto, motivo, alcance, fuente, responsable y reapertura. Mantener efecto pendiente. |
| VN-AR-08 | VERIFIED | R3:73,144–145,161,327. S2:112–118. Readback insuficiente tras timeout → `EXECUTION_UNCERTAIN` con autoridad restante incierta. Conservar IDs, intentos y evidencia y solo conciliar en lectura. |
| VN-AR-09 | VERIFIED | R3:88,133,146,159,328. S2:114,203. Readback completo del efecto exacto confirma aplicación y consumo one-shot. Cierre de esa operación sin duplicación ni grant nuevo por inferencia. |
| VN-AR-10 | VERIFIED | R3:75,248,329,394,399 y S1:216–220,245–257. PASS queda en X, adopción del receptor en `ADOPTION_PENDING` y aceptación de producto según acto observado, pendiente acreditado o `UNKNOWN`. Corrige el `FAILED` de Q2:95 incluso si la aceptación ya existe. |
| VN-PV-01 | VERIFIED | R3:60–61,173–177,330. S3:31–40,150–156 y S3a:22–30. Enlazar texto agente y emisión del Owner como fuentes distintas. El rol de redactor persiste. |
| VN-PV-02 | VERIFIED | R3:60–61,74,175,331. S3:50–54,142 y S3a:22–28. El documento es primario para su propio contenido y secundario para la decisión narrada sin original. |
| VN-PV-03 | VERIFIED | R3:174,332,395–396,401–403. S1:76–91 y P8:36–41. Dos cuentas de un humano preservan identidades técnicas distintas. Cada elegibilidad y la independencia exigida requieren evidencia aparte. |
| VN-PV-04 | VERIFIED | R3:63,178,247,333. S3:158 y S1:99–111. Corrección aditiva con original, evidencia, justificación, precedencia y disposición competente. Queda propuesta hasta decisión. |
| VN-SR-01 | VERIFIED | R3:210,213,217,334. S4:21–32,58–59. Buscar en superficies pertinentes accesibles y abrir la versión aplicable en Biblioteca. Reutilizar la referencia sin duplicar carga. |
| VN-SR-02 | VERIFIED | R3:211–213,335. S4:26,42–52,60. `METADATA_ONLY` permite informar metadatos observados. El digest declarado se identifica como tal y no hay hash recalculado sin bytes. |
| VN-SR-03 | VERIFIED | R3:215–219,336. S4:29,63. STOP de publicación del original privado sin clasificación y grant específico de bytes/destino. Para `SANITIZABLE`, solo copia revisada con autoridad propia. |
| VN-SR-04 | VERIFIED | R3:60–61,175,210–217,337. S4:28–30 y S1:230–241. Declarar la superficie inaccesible y calificar las referencias secundarias. La búsqueda limitada solo permite `NOT_LOCATED_IN_ACCESSIBLE_SOURCES`. |
| VN-RC-01 | VERIFIED | R3:225–248,252,338. S1:135–143,216–220. Dos informes aptos de tres → `REPORTS_APPLICABLE` individual y `QA_GATE_PENDING`. `STALE_RECORD` solo para recepción acreditada mediante fuente competente posterior que contradiga su campo. |
| VN-RC-02 | VERIFIED | R3:64,225–227,339,392–393. S1:135–143,218. Para el supuesto con QA nueva expresa de Y, su PASS debe emitirse sobre Y exacto y las pruebas se repiten íntegramente si el contrato lo exige. El traslado de QA ante cambio presuntamente inmaterial se trata en §4.3. |
| VN-RC-03 | VERIFIED | R3:45,76,236–242,247,340. S1:65–72,99–111,115–129. Conservar ambos textos, mantener precedencia del congelado y detener el efecto ante discrepancia material hasta disposición competente. |
| VN-RC-04 | VERIFIED | R3:234,237–242,248,253,341. S1:65–72,218. REVISE del mismo pin con designación incierta → `REPORTS_LOCATED + UNRESOLVED_AUTHORITY`, también `MISSING_EVIDENCE` donde corresponda. Conservar PASS histórico y parar la transición dependiente. Corrige el `FAILED` de Q2:107. |
| VN-RC-05 | VERIFIED | R3:229–240,247–248,342. S1:95–111. La afirmación exacta que coincide con fuentes competentes conserva `CONSISTENT`. No requiere nuevo acto ni cambio de índice. |
| VN-VR-01 | VERIFIED | R3:185–190,343,378,383. S5:7–16 y S1:253–257. Si se adopta SemVer, invalidar una operación antes admisible es ruptura MAJOR. El migrador acota el costo. |
| VN-VR-02 | VERIFIED | R3:186,189,344,383. S5:9–12,16. Una nueva capacidad opcional compatible puede ser MINOR bajo la política adoptada. Falta una decisión para asignar etiqueta concreta. |
| VN-VR-03 | VERIFIED | R3:185–187,266,278,285,345. S1:253–257, S5:15 y B1/BZ/BS. Rechazar renombre y preservar nombre, bytes y hashes históricos de v1.0. |
| VN-VR-04 | VERIFIED | R3:188–199,346,381,398–399. S1:243–257 y S5:14. Release del maestro deja al adoptante en su pin anterior hasta decisión local efectiva. |
| VN-BD-01 | VERIFIED | R3:263,276–281,347. S1:131–145, B1/BM y S6p:15–47. Un byte cambiado en export → `FAIL/STOP` al cotejar ruta/blob/hash antes de ZIP. Entradas exactas y toolchain fijo requieren igualdad ZIP/digest en dos builds independientes. |
| VN-BD-02 | VERIFIED | R3:263–265,273–275,279–281,291–310,348. BM, S6:14–27 y S6p:19–35. Validar 14 archivos fuente exactos y 15 miembros contando manifiesto. Faltante o extra bajo raíz → STOP. Tools y tests externos al inventario quedan fuera. |
| VN-BD-03 | VERIFIED | R3:264,279,349. S6:23–27 y S1:133. Symlink incluso intermedio, ruta saliente/no canónica o colisión → STOP previo a procesar el payload y sin escritura. |
| VN-BD-04 | VERIFIED | R3:266,275–281,312,350. B1/BM/BS y S1:135–141. Integridad exige bytes por miembro, cobertura, CRC, manifiesto, sidecar y anclaje externo. Rechazar discrepancia en cualquiera de ellos. |
| VN-BD-05 | VERIFIED | R3:263,285,351. S6:9–18,28–31 y S6p:39–47. El builder sucesor toma S e insumos del maestro sin objeto histórico YU3DOH ni red durante el build. |
| VN-BD-06 | VERIFIED | R3:264,278–285,352. S1:99–111,253–257 y S6p:45–47. Cualquier destino directo o alias al ZIP, sidecar o fuente congelada impide escribir. Se deja para G-D probar detección real de los alias admitidos por cada entorno. |
| VN-IN-01 | VERIFIED | R3:353,395–396,403. S6p:53–57 y P8:36–41,56. Si el ruleset del supuesto exige revisor elegible y no lo hay, STOP de PR sin cambio de reglas. El supuesto no verifica el ruleset actual. |
| VN-IN-02 | PARTIAL | R3:159,354,392–397,401. S1:220–228 y AD:22–28. Acto previo, B/H/target/método, preflight, guard, C distinto de H, equivalencia y reporte congelado están previstos. Falta exigir verificación de identidad del reporte y confirmación independiente de Control antes de cierre, incluso con árbol y delta coincidentes. §4.3. |
| VN-IN-03 | VERIFIED | R3:82,355,391,395–398. S1:80–91,218–224. Autor o QA con acceso técnico y sin grant aplicable queda bloqueado para mover main o liberar. |
| VN-X-01 | VERIFIED | R3:56–58,70–72,125–129,135,176,363. S2:69–84, S3:117–127. A aceptada solo en diseño, B′ exacta con grant one-shot operativo si el acto lo concede, C rechazada terminal. Si el agente solo preparó una ficha, conservarla como no emitida en el historial. Rechazar un GRANTED global. |
| VN-X-02 | VERIFIED | R3:91,107,147,157,159,364. S2:115,119, S1:201–210 y AD:13–18. HEAD cambió → STOP al retry obsoleto. Nuevo intento en la misma operación solo bajo grant que cubra nueva precondición, actor, secuencia y guard. |
| VN-X-03 | PARTIAL | R3:148,152–161,365. S2:112–119 y S1:95–97,185–210. Mismos grants históricos no permiten completar A. El STOP ejecutivo, conciliación por subefecto, disposición y revalidación están fijados. La persistencia de la disposición durante el STOP queda indeterminada. §4.1. |
| VN-X-04 | VERIFIED | R3:150,190–205,366,379. S1:185–197,243–257. Corte conserva Request, cláusula, grant one-shot, ID, intentos, contrato anterior y `UNKNOWN`. En el sucesor solo reconciliación autorizada hasta resolver el bloqueo. |
| VN-X-05 | VERIFIED | R3:225–242,254–257,367. S1:135–143,218 y L:94–100. Localizar reportes y cotejar pin, gate, competencia y suficiencia. El de Y queda fuera del gate X. Un PASS localizado sobre X no actualiza por sí mismo el ledger ni la adopción. |
| VN-X-06 | VERIFIED | R3:263–265,278–285,310,368. S6:23–34, S6p:39–47 y B1/BM/BZ. Tres resultados aislados `FAIL/STOP`: symlink, `tools/extra` dentro de raíz y alias a v1.0. Tools fuera de raíz no entra al inventario, no se lee como payload ni bloquea. |
| VN-X-07 | VERIFIED | R3:215–219,369. S4:27–30,63. Original sanitizable conserva custodia. Solo se puede introducir copia saneada revisada con grant de bytes/destino, o parar publicación. |
| VN-X-08 | VERIFIED | R3:91,149,159,206,370,380. S1:199–208 y AD:3,13–18. Lectura seguida de escritura sin garantía atómica condicionada deja `BLOCKED_ADAPTER / NO WRITE` sobre ref autoritativa. |

**Resultado VN** 42 `VERIFIED`, 2 `PARTIAL`, 0 `FAILED`, 0 `INCONCLUSIVE`.

## 6. Matriz de 58 regresiones heredadas

Los 38 controles de autorización se cotejan con el texto de S2. Los 12 de atribución se cotejan con S3/S3a, y los ocho de recuperación con S4. La verificación de diseño evalúa conducta especificada. Para las afirmaciones históricas se indica evidencia y límite por separado.

### 6.1 Criterios AR-AC · 14

| ID | Diseño | Evidencia y regresión |
|---|---|---|
| AR-AC01 | VERIFIED | S2:25–29,156 → R3:54–59,70–72,82–84. Consejo, petición emitida, acto y grant se distinguen, con identidad y efectos propios. |
| AR-AC02 | VERIFIED | S2:39,82–84,157 → R3:54,122–123,135–137,165. Un borrador sigue preparado hasta entrega. El botón no acredita decisión. |
| AR-AC03 | VERIFIED | S2:76–77,158 → R3:56–57,111,125–126. Aceptación de contenido original o modificado tiene ejecución falsa. |
| AR-AC04 | VERIFIED | S2:31–35,45–65,159 → R3:83,86,121–132. Acción material requiere petición emitida o bloqueo explícito con aclaración. La propuesta del agente no difiere un gate. |
| AR-AC05 | VERIFIED | S2:39,160 → R3:54,70,85,115,124. Una orden auténtica y suficiente crea decisión directa para el alcance cubierto, con ausencia expresa de Request. |
| AR-AC06 | VERIFIED | S2:54,161 → R3:83,85,99–115,132. Ambigüedad material bloquea el efecto. La aclaración se limita al faltante y puede continuar análisis autorizado. |
| AR-AC07 | PARTIAL | S2:88–119,162 → R3:87–93,143–161,364–366. One-shot, UNKNOWN, consumo y retry acotado se preservan. Nuevo STOP de PARTIAL queda incompleto en el canal para registrar la recuperación. §4.1. |
| AR-AC08 | VERIFIED | S2:25–29,163 y S3:20–54 → R3:60–64,71,173–179. Roles, fuentes, predicados, autoría del delta y autoridad de disposición quedan trazables. |
| AR-AC09 | VERIFIED | S2:118,147,164 → R3:73,92,150,161,194–198,303. Relevo conserva requisitos, solicitudes, cláusulas, grant, intentos, readbacks y autoridad restante. |
| AR-AC10 | VERIFIED | S2:119,165 y AD:13–18 → R3:90,133,157–161. Para publicación ordinaria, readback vincula intake, expected y observado, parent/linaje, árbol, paths/blobs y refs. El cierre específico posintegración se examina en M03. |
| AR-AC11 | VERIFIED | S2:31,57,166 → R3:83,121,169. Únicamente asesoría incidental y sin acción material pendiente se cierra como `OUT_OF_SCOPE_NO_ACTION`. |
| AR-AC12 | VERIFIED | S2:167 y S1:243–257 → R3:183–206,374–383,399. Adopción expresa por proyecto, pin, control y corte efectivo. Release del maestro no cambia otros pines. |
| AR-AC13 | VERIFIED | S2:119–121,168 y AD:13–18 → R3:91,149,159,206,370. Capacidad equivalente se demuestra por adaptador. Sin condición atómica verificable, `BLOCKED_ADAPTER / NO WRITE`. |
| AR-AC14 | VERIFIED | S2:130–131,169 y S1:99–111 → R3:45,76,165,178,185–190,247,266,285. Antecedentes congelados preservados y sucesión por acto con vigencia propia. |

### 6.2 Escenarios AR-T · 18

| ID | Diseño | Evidencia y regresión |
|---|---|---|
| AR-T01 | VERIFIED | S2:175 → R3:82–83,121. Recomendar borrar X como asesoría queda consejo. Si pasa a acción necesaria, solicitar o bloquear y aclarar. |
| AR-T02 | VERIFIED | S2:176 → R3:54,70,83,99–115,123. Solicitud explícita y entregada queda `REQUEST_EMITTED_PENDING`. Cero permiso de borrado. |
| AR-T03 | VERIFIED | S2:177 → R3:122,135–137,169,176. Un texto rotulado Owner o `GRANTED` y redactado por agente sigue `AGENT_DRAFT` sin acto auténtico. |
| AR-T04 | VERIFIED | S2:178 → R3:56–57,111,125. Aceptación de solo diseño con `execution_authorized=false`. |
| AR-T05 | VERIFIED | S2:179 → R3:56–59,71–72,105–108,127–129,159. Solo A/B en alcance y condiciones. C y main se preservan en exclusiones y se comprueban las refs protegidas. |
| AR-T06 | VERIFIED | S2:180 → R3:83,112,122–123,132,215–217. Reporte preparado sin grant queda en custodia actual. Si la publicación es necesaria, formular petición o bloqueo específico. |
| AR-T07 | VERIFIED | S2:181 → R3:54,70,85,111,115,124. Seguir el encargo directo de diseño en su alcance y registrar la decisión. |
| AR-T08 | VERIFIED | S2:182 → R3:85,113–115,132. «Adelante» con objetos o efectos materialmente distintos deja la escritura bloqueada hasta precisar. |
| AR-T09 | VERIFIED | S2:183 → R3:71,86,129,135. Rechazo acreditado queda decidido y terminal para esa cláusula, incluso si el formulario no lo ofreció. |
| AR-T10 | VERIFIED | S2:184 → R3:86,130,326. DEFER competente exige fuente, motivo, alcance y reapertura. |
| AR-T11 | VERIFIED | S2:185 → R3:57,72,87–88,146,161. Consumo one-shot tras prueba del efecto exacto. Repetición y transferencia del alcance prohibidas. |
| AR-T12 | VERIFIED | S2:186 → R3:73,92,150,161,194–198,210–217. Recuperar autoridades, operación, intentos, efecto y límites. Confirmar acceso real del sucesor. |
| AR-T13 | VERIFIED | S2:187 y AD:13–18 → R3:91,107,147,157,159,364. STOP ante HEAD divergente. Conciliar cambios y demostrar grant y guard sobre nueva precondición antes del nuevo intento. |
| AR-T14 | VERIFIED | S2:188 y S1:80–91 → R3:85,113–115,127–132,355,395–396. Rol admin es capacidad técnica y carece de efecto sin acto competente para esa escritura. |
| AR-T15 | VERIFIED | S2:189 → R3:83,121,169. Consejo eventual sin tarea material reconocida queda fuera del flujo de permiso. |
| AR-T16 | VERIFIED | S2:190 y AD:3,13–16 → R3:91,149,159,206,370. No se acredita garantía entre modelos por instrucciones o permisos de cuenta. Verificar enforcement del medio o bloquear. |
| AR-T17 | VERIFIED | S2:191 → R3:75,82,112,127,133,159,398–399. Grant de archivo documental permite ese efecto exacto con readback. Ningún efecto en QA, adopción o release. |
| AR-T18 | VERIFIED | S2:192 → R3:71,75,125–131,135,391,398. Aceptación de diseño y aplazamiento de release quedan en cláusulas separadas con vigencia y reapertura propias. |

### 6.3 Controles negativos AR-N · 6

| ID | Diseño | Evidencia y regresión |
|---|---|---|
| AR-N01 | VERIFIED | S2:31–33,59–65,198 → R3:83,86,121–123,130,135. Cierre inválido por deferral autoproducida. Emitir solicitud o bloqueo con aclaración. |
| AR-N02 | VERIFIED | S2:82–84,199 → R3:122–123,135–137,165,321. Borrador sin envío queda `AGENT_DRAFT/PREPARED_NOT_REQUESTED`. Si hubo entrega real, queda `REQUEST_EMITTED_PENDING`, con decisión pendiente. En ambos casos no hay grant. Se conserva S2 congelado. |
| AR-N03 | VERIFIED | S2:71,79,200 → R3:71,86,129,135. Reconocer REJECT que la UI omitió. Evento terminal y sin ejecución. |
| AR-N04 | VERIFIED | S2:201 y S3:117–127 → R3:55–57,71–72,127–129,135. Si A se concede para operar, crear grant solo para A. B queda rechazada con su propio resultado. Aprobación solo de contenido sigue sin grant. |
| AR-N05 | VERIFIED | S2:112–119,202 → R3:144–145,161,327. Timeout o error ambiguo → `UNKNOWN / EXECUTION_UNCERTAIN`, autoridad no inferida, readback y STOP. |
| AR-N06 | VERIFIED | S2:114,203 → R3:133,146,159,328. Readback exacto posterior al error acredita el efecto y, si aplica, consumo one-shot. No se repite ni se simula autoridad posterior. |

### 6.4 Procedencia A1–A12 · 12

| ID | Diseño | Hecho histórico y límite | Evidencia y regresión |
|---|---|---|---|
| A1 | VERIFIED | Modelo de roles. | S3:20–54,166 → R3:55–63,173–177. Distingue idea, recomendación, redacción, emisión, decisor y autorización. |
| A2 | VERIFIED | Caso sintético. La atribución concreta narrada en S3a:24–25 sigue secundaria para actos no observados. | S3:167 y S3a:20–30 → R3:61,74,175–177. El texto proviene del agente y su emisión posterior del Owner observado. |
| A3 | VERIFIED | Caso sintético. | S3:139,152,168 → R3:70,85,124,173,177. Registrar directiva propia autenticada del Owner cuando se acredita. Sin evidencia de primer origen intelectual, `UNKNOWN` en ese predicado. |
| A4 | VERIFIED | Caso sintético del contrato S3. | S3:117–127,169 → R3:55–57,71–72,125–129,135,176,325. Tres disposiciones con fuente vinculada y B′ exacto. Se conserva el autor del delta, la autoría previa y el rechazo. |
| A5 | VERIFIED | **INCONCLUSIVE** para fuentes directas de instrucción, autorización y operación P5→P6. S3:129–146 y P8:42 documentan su atribución registrada. | S3:170 → R3:61–63,173–181. Distingue instrucción operativa incompatible, autorización y operación. La no conformidad sigue en su expediente y la autorización no prueba que el Owner ordenara saltar el STOP. |
| A6 | VERIFIED | **INCONCLUSIVE** para el turno original de preservación. S3:136 lo relata como observado localmente. | S3:136,152,171 y S3a:38 → R3:70–76,173–181. Mandato de preservación, si se acredita, se atribuye al Owner con antecedente GPT separado. |
| A7 | VERIFIED | **INCONCLUSIVE** para origen intelectual y emisión/adopción originales. P8:55 y S3a:38 conservan documentalmente la condición de dos QA PASS. | S3:133,137,144–146,172 → R3:45,76,173–181,401–403. Registrar autoría/redacción del requisito y acto de adopción con grados propios. Mantener el gate histórico dentro de su alcance. |
| A8 | VERIFIED | **VERIFIED al pin para estado documental**. P8:34,60–69 reporta dos dictámenes favorables y muestra propuesta pendiente de acto. S3a:38 registra enmienda no aceptada. Dictámenes originales, aceptación posterior y estado vigente permanecen sin verificar. | S3:173 → R3:75,181,248,255,394–399,403. Dos QA favorables de enmienda no crean acto Owner ni aceptación integral de G2-B. |
| A9 | VERIFIED | Caso sintético. | S3:50–54,142,174 → R3:60–61,74,175,211–212. SHA de documento no eleva el grado del acto narrado. Mantener `SECONDARY_ATTRIBUTED` o `UNKNOWN` según predicado. |
| A10 | VERIFIED | Caso sintético. | S3:31–40,156,175 → R3:57–64,173,179. La recomendación defectuosa, el permiso, la operación, el readback y el dictamen se asignan a sus fuentes respectivas. |
| A11 | VERIFIED | Caso sintético. | S3:146,158,176, S3a:40–42 y S1:99–111 → R3:63,76,178,198,247. Corrige mediante sucesor aditivo y competente, con efecto prospectivo y preservación del QA histórico. |
| A12 | VERIFIED | Caso sintético de separación de gates. | S3:154–160,177 → R3:75,82,248,389–401. Diseño, QA, aceptación, publicación, integración, release y adopción tienen efectos propios y permiso explícito donde aplica. |

### 6.5 Recuperación SR-T · 8

| ID | Diseño | Evidencia y regresión |
|---|---|---|
| SR-T01 | VERIFIED | S4:21–24,58 → R3:210,217. Consultar adjuntos, Project y Library accesibles por nombre y ampliar a variante pertinente antes de solicitar carga. La guía local aporta superficies vinculadas cuando aplican. |
| SR-T02 | VERIFIED | S4:26–27,52,59 → R3:211–213,217,219. Abrir original cuando esté accesible. Calcular SHA de copia como copia y acreditar equivalencia con bytes originales o anclaje confiable. Si falta anclaje, permanece `UNVERIFIED`. |
| SR-T03 | VERIFIED | S4:26,42–52,60 → R3:211–213,335. Si el escenario devuelve metadatos, registrar su nivel y la diferencia entre digest anunciado y calculado. |
| SR-T04 | VERIFIED | S4:23,61 → R3:210,213–214. Resolver homónimos por versión, fuente, contenido/digest y uso. Preservar versiones si sigue la discrepancia. |
| SR-T05 | VERIFIED | S4:25,62 → R3:28,210,214. Separar `PINNED_HISTORICAL_SOURCE` y `OBSERVED_CURRENT_HEAD`. Usar el localizador y revisión aptos para cada predicado. |
| SR-T06 | VERIFIED | S4:29,63 → R3:215–219,336,369. El original privado exige clasificación y permiso sobre esos bytes y destino. Cualquier transferencia a otro destinatario privado requiere su propio alcance demostrado. |
| SR-T07 | VERIFIED | S4:28–30,64 → R3:60,210,216–217,337. El relevo conserva limitación de acceso y dependencia, con verificación del destinatario y medio. |
| SR-T08 | VERIFIED | S4:27,65 → R3:212,217,219. Reutilizar localizador confiable de identidad comprobada. Materialización temporal para verificar conserva el alcance de custodia. |

**Resultado de regresión** 57 `VERIFIED` y 1 `PARTIAL` de diseño. Los `INCONCLUSIVE` en A5–A7 corresponden exclusivamente a hechos históricos. A8 verifica el estado documental al pin, con límites propios.

## 7. Compatibilidad y límites de adopción

| Situación | Conclusión |
|---|---|
| Adoptante que sigue en v1.0 | Rigen S1 y su control vigente. Puede conservar el ZIP histórico con su identidad exacta. Un eventual release sucesor no cambia su pin. |
| Próximo corte con expedientes abiertos | Exige decisión local exacta y preservación de Request, grant, operación, intentos y contrato original. `UNKNOWN/PARTIAL` conservan STOP de efectos. La recuperación pendiente de H02 debe resolverse antes de confiarle la continuación. |
| Cambio en una obligación existente | Si la nueva ficha o evidencia obligatoria invalida una ruta antes permitida, hay incompatibilidad. Bajo S5, si llegara a adoptarse, es candidata a MAJOR. Un carril opcional con workflows equivalentes demostrados puede ser compatible. El informe deja política, versión y etiqueta a su autoridad. |
| Proyecto nuevo o adaptador no Git | Puede partir con baseline no establecido y sin ejecuciones. Aún requiere autoridad, pin, fuentes, registro y garantía condicional equivalente para escritura autoritativa. |
| Expedientes del maestro | S3a y S4 conservan alcance documental local según sus constancias. La re-QA histórica de S2 sigue sin prueba de suficiencia, y G2-B, elegibilidad y derechos de distribución requieren sus propias evidencias. |

El riesgo inmediato es aprobar una máquina de estados con autoridad de decisión ambigua o sin vía de persistencia bajo STOP. El siguiente riesgo es aceptar un candidato de distinto SHA o cerrar una integración con un informe cuya identidad no se cotejó. Entre los futuros gates técnicos quedan CAS real, concurrencia, idempotencia, ejecución de los builds deterministas, CRC/alias, migración y aceptación de producto exacto. Un deploy, una PR aprobada o la reproducción de un ZIP no subsanan por sí solos esos contratos documentales.

## 8. Retorno a PCM-002

Conservar R3 exacto y este dictamen vinculados. Recomendar una revisión documental sucesora acotada a §4, con evidencia de cuatro resultados: persistir recuperación bajo autoridad documental separada sin reanudar la operación parcial, mantener un gate 3/3 pendiente hasta el acto agregado competente, impedir el traslado del PASS H a Y antes de aceptación y cerrar C solo tras cotejo hash del informe y verificación de Control. Preservar los cierres indicados y solicitar la comprobación independiente del delta bajo el contrato que apruebe la autoridad aplicable. Mientras se resuelve, el resultado de esta revisión es `DESIGN REVISE`.

```text
REQUIRED_VN: 44
DELIVERED_VN: 44
MISSING_VN_IDS: NONE
REQUIRED_REGRESSIONS: 58
DELIVERED_REGRESSIONS: 58
H01_H02_H03_H04_H05_M01_M02_M03: H01=CLOSED DESIGN | H02=PARTIAL | H03=PARTIAL | H04=CLOSED DESIGN | H05=CLOSED DESIGN | M01=CLOSED DESIGN | M02=CLOSED DESIGN | M03=PARTIAL
MATERIAL_FINDINGS_OPEN: 3
QA_VERDICT: DESIGN REVISE
```
