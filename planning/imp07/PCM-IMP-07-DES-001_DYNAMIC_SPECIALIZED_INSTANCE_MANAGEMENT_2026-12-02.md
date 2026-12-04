# PROJECT CONTROL MASTER — PCM-IMP-07-DES-001
## Diseño aditivo: identificación y gestión dinámica de instancias especializadas

**Fecha:** 2026-12-02  
**Originador del hallazgo comunicado:** PROJECT_CONTROL / PC-003, Bot MO-SHI; traslado del Owner a PCM-002.  
**Preparador de esta propuesta:** PCM-002 / Project Control Master.  
**Autoridad para este trabajo:** Owner `GRANTED`, exclusivamente para preparación documental de `PCM-IMP-07` en esta conversación.  
**Estado:** `DESIGN PROPOSAL / PREPARED LOCALLY / NOT INTEGRATED INTO R5 / NOT INDEPENDENTLY QA'D / NOT IMPLEMENTED / NO GITHUB WRITES`.  
**Tipo:** mejora de contrato portable, derivada de un hallazgo de campo; no es una actualización del protocolo v1.0 vigente.  
**Ámbito de la propuesta:** instancia lógica y ciclo de vida de encargos especializados. **No** creación técnica de sesiones, cuentas, herramientas o permisos.  
**Diseño base recibido y aceptado:** `PCM-P1-VNEXT-DES-005 / R5`, **80,424 bytes**, SHA-256 `25e0618857fb42d71a1c74157c9b977d55954feab944c6d9bb409b667ada47ea`. El Owner comunicó `PCM-P1-VNEXT-G-C — DESIGN ACCEPTED`. Este documento NO modifica R5 ni altera el acto G-C.

---

## 1. Resumen y decisión técnica recomendada

**Recomendación:** incorporar al *futuro sucesor de R5* una regla explícita **«identidad persistente de instancia antes del despacho operativo»**, reutilizando `INSTANCE_REGISTRY.md`, `ROLE_REGISTRY.md`, `TRANSFER_ENVELOPE.md` y `START_HERE.md`, con adaptación focalizada de §12 del protocolo nuevo.

**Diagnóstico exacto:**
- El protocolo v1.0 **sí** distingue encargo, rol, instancia y conversación. Una instancia es un registro durable de responsabilidad, no una pestaña de chat (v1.0 §12).
- La plantilla v1.0 **sí** contempla `INSTANCE ID / ROLE / ACTOR` y los sobres ya contienen `SOURCE ROLE / INSTANCE` y `TARGET ROLE / INSTANCE`.
- No hay, sin embargo, una **regla universal, verificable y previa al despacho** que obligue a asignar, persistir y comprobar un identificador **propio de la instancia especializada**, distinto del ID del encargo.
- Bot MO-SHI contempla una solución de compatibilidad: cuando no hay ID de instancia verificable, utiliza el **ID de encargo como localizador**. Esa solución documental de v1.0 permite una referencia provisional, pero no resuelve de forma permanente el ciclo de vida por instancia.
- Exigir identidad propia a toda **nueva** instancia especializada es una mejora prospectiva. No implica que las instancias históricas de v1.0 fueran inválidas ni que el campo opcional de *convención de nombres* de §12 permita omitir toda identidad.

**Valor:** distinguir el actor que responde y su continuidad de los múltiples encargos y chats utilizados, con recuperabilidad sin memoria. **Coste:** una nueva comprobación de intake/registro; no servidor, base de datos ni infraestructura nueva.

**Decisión reservada:** admitir este alcance adicional en el producto, definir compatibilidad y versión, ordenar QA del delta y autorizar cualquier implementación futura. Ninguna de esas decisiones se presume concedida por la autorización de este documento.

## 2. Evidencia y precedencia verificadas

| Fuente | Identidad exacta | Hecho sustentado | Límite |
|---|---|---|---|
| v1.0 §12 | `KhaosMagnus/Project-Control`, `dev/portable@e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6`, `bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/protocol/GENERIC_PROJECT_CONTROL_PROTOCOL-v1.0.md`, **Git blob** `1ac3689c1e811d1594291afee6b2c1c6efd093d0` | Distingue `assignment / role / instance / conversation`; criterios de reutilización, sucesión, rollover; convenciones de nombres opcionales (§12, líneas 185–197). | Es contrato histórico FROZEN, no reformable por este anexo. |
| Instancias v1.0 | Mismo commit, `bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/templates/INSTANCE_REGISTRY.md`, blob `8a7a5d5231d9ac53aaeb2f40993e2f0040a18027` | Contiene `INSTANCE ID / ROLE / ACTOR`, misión, autoridad, revisión, sucesión, recuperación. | Es plantilla de trabajo, no gate exhaustivo de despacho. |
| Transferencia v1.0 | Mismo commit, `bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/templates/TRANSFER_ENVELOPE.md`, blob `b46aa8896d50db18d6c96177b8285fcf048f71a0` | Contiene fuente y destino por rol/instancia y obliga a verificar rol/autoridad. | No define prueba de unicidad, existencia y estado de los dos IDs. |
| Roles v1.0 | Mismo commit, `bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/templates/ROLE_REGISTRY.md`, blob `81002c375212530db94be5eb4faf61f2da9c793b` | Separa función y decisión; prevé asignación antes de usar, delegaciones y combinaciones de roles. | Un rol no identifica una instancia individual. |
| Bootstrapping v1.0 | Mismo commit, `bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/START_HERE.md`, blob `96c3f6d5403ff7857f94c32b8fa4ceb5499edd31` | Exige registro durable y configuración de identidad y autoridad para la instancia bootstrap/control. | No establece un gate detallado para cada especialista creado posteriormente. |
| Instancias reales MO-SHI | `KhaosMagnus/Bot-MO-SHI`, `meta/project-control@2477f1d819eedfafa5512e72948e3f9df5818011`, `INSTANCE_REGISTRY.md`, blob `b8e714f8e9aecdcb365b1e458f0ed36a790bdb33` | Línea 10 usa temporalmente ID de encargo si no existe ID verificable; el registro distingue PC-002/PC-003 y ciertos evaluadores históricos. | Es estado observado **en ese commit**; no confirma el alta actual de PAD-001 o IDQA-001 en otros soportes. |
| Estado MO-SHI | Mismo commit, `PROJECT_STATE.md`, blob `b5fbfc9afffea935d07ef1d432cb68793fbafeb4` | El adoptante está pinneado a protocolo v1.0; sus propias autorizaciones y control local rigen. | No se migra por aprobar este anexo. |
| Diseño de nuevo producto | R5 local aceptado por Owner, SHA-256 `25e0618857fb42d71a1c74157c9b977d55954feab944c6d9bb409b667ada47ea` | §2: objetos de Request/Decision/Grant/Operation/QA; §4: procedencia; §9: mapa de plantillas; §11: compatibilidad; §12: gates. | **Exactitud de R5 permanece intacta**; nuevo contenido requiere sucesor y QA nuevos. |
| Hallazgo de campo | Transferencia del Owner: `PC-003 → PCM-002 / Dynamic Specialized Instance Management` | Reporta encargos especializados inicialmente sin identificadores persistentes y propone el mecanismo. | El relato es evidencia directa de la **comunicación**, no prueba de todas las conversaciones originales no inspeccionadas. |

La fuente de verdad para los archivos y commits es GitHub. El mensaje directo del Owner es fuente de su autorización **de diseño documental**. Una lectura de SHA autentica bytes, no por sí sola quién originó una idea ni facultades de un actor.

## 3. Definiciones y separación de identidades

| Concepto | Identidad propuesta | Semántica |
|---|---|---|
| Proyecto | `project_id` | Espacio de unicidad y de autoridad: p. ej. `BOT-MO-SHI`. |
| Rol o función | `role_id` | Responsabilidades y límites aplicables: `PRODUCT_ARCHITECTURE_DESIGNER`, `INDEPENDENT_DESIGN_QA`. Muchos actores/instancias pueden desempeñar un rol, sujetos a política. |
| Instancia lógica | **`instance_id`** | Identidad estable de una unidad asignada y responsable, con historial recuperable. No es la identidad de cuenta, chat, motor LLM, servidor ni persona. |
| Encargo | `assignment_id` | Orden concreta, misión, versión, entrada/entrega y decisión de autorización; una instancia puede acumular varios encargos documentados sin absorber permisos entre ellos. |
| Revisión/candidato | `candidate_revision` | Blob, archivo y hash o commit concretos revisados; no se infieren del número de encargo ni de instancia. |
| Actor | `actor_id` + `actor_kind` | Persona/agente/modelo/cuenta efectiva cuando es acreditable; se separa de rol y unidad de trabajo. `UNKNOWN` cuando no comprobado. |
| Conversación | `conversation_locator` o `UNAVAILABLE` | Ruta de transporte, variable entre rollovers. No sustituye la instancia ni prueba continuidad por sí sola. |
| Decisión / grant | `decision_id` / `grant_id` | Únicas fuentes de permiso en su dominio; **ni el instance_id ni el rol generan autoridad**. |
| Fuente de control | `control_revision` | Snapshot exacto del registro y autoridad vigentes al intake; el HEAD vivo se inspecciona antes de cualquier publicación. |

**Unicidad:** la clave compuesta `project_id + instance_id` es única y **no reutilizable** dentro de la historia del proyecto, incluso tras cierre o sucesión. La sintaxis (p. ej. `PAD-001`) es configurable: una convención de prefijo/numeración **no es obligatoria**. Lo obligatorio es la identidad explícita, durable e inequívoca.

**Comportamiento del modelo:** crear un registro de instancia describe una **asignación lógica**. No crea automáticamente un nuevo chat, usuario, proceso, token, instalación GitHub, permiso, aislamiento ni humana independencia. Una cuenta de ChatGPT puede hospedar varias conversaciones sin aportar por sí misma separación de actores o de personas.

## 4. Contrato normativo propuesto para un sucesor futuro (IMP-07)

Los MUST/SHOULD que siguen son **candidatos**, no obligaciones del protocolo v1.0 actualmente adoptado.

### IM-01 — Gate de identificación previa

Antes del **primer despacho operativo** a una nueva instancia especializada, el coordinador MUST:

1. Confirmar que el trabajo está dentro de la autoridad delegada o dispone del acto requerido; identificar alcance y fuente.
2. Verificar si existe una instancia registrada válida y reutilizable para ese rol y misión.
3. Si se requiere nueva, asignar `instance_id` único, registrar la relación con proyecto/rol/encargo, la política de autoridad, estado y ruta de recuperación.
4. **Persistir y verificar mediante readback** ese registro en el control autoritativo del adoptante bajo un grant de publicación propio; no inferir éxito de un intento de escritura incierto.
5. Despachar una transferencia con fuente y destino verificables y el encargo exacto.

Si falta autoridad para crear/publicar el registro o el registro durable no es accesible, el estado es `IDENTITY_REGISTRATION_BLOCKED`: se puede preparar una **propuesta**, pero no declarar activada la nueva instancia ni despachar como si existiera.

**Reserva:** esta regla no autoriza al coordinador a crear una nueva **función con competencias reservadas**, a nombrar por sí mismo QA que requiere designación separada ni a comprar/provisionar infraestructura. Asignar una instancia **dentro de roles y delegaciones existentes** no concede permisos nuevos.

### IM-02 — Registro mínimo por instancia

Cada entrada propuesta contendrá al menos:

```text
PROJECT_ID
INSTANCE_ID                      # id estable, no reciclable
ROLE_ID                          # referencia a Role Registry
MISSION_BOUNDARY                 # alcance, prohibiciones, salida esperada
STATUS                           # ciclo de vida, con fecha y fuente
CREATED_BY / CREATION_AUTHORITY  # quién y qué acto permite asignar
ASSIGNMENT_IDS                   # 0..N, cada orden tiene identidad propia
ACTOR_BINDING                    # actor comprobado o UNASSIGNED/UNKNOWN
CAPABILITIES_ATTESTED            # verificadas, o NOT_VERIFIED
AUTHORITY_REFS                   # solo referencias a grants/delegaciones
INPUT_CONTROL_REVISION           # pin de intake
CURRENT_ROUTE / RETURN_ROUTE     # localizadores recuperables
PREDECESSOR / SUCCESSOR          # identidad y motivos, o NONE
EVIDENCE_AND_CHECKPOINTS         # fuentes, readback, pendientes, bloqueos
RECOVERY_LOCATION                # índice/control que otra instancia puede abrir
```

`MISSION_BOUNDARY` no sustituye el contrato de encargo; `AUTHORITY_REFS` no sustituye el acto competente ni su vigencia. Valores desconocidos se declaran como tales. No almacenar tokens, claves, secretos ni enlaces privados innecesarios en un repositorio público.

### IM-03 — Ciclo de vida y transiciones

| Estado | Significado | Transición exigida / límite |
|---|---|---|
| `RESERVED` | ID asignado y no reciclable; actor puede no estar vinculado; no ha actuado. | Requiere publicación del registro de reserva. No implica instancia ejecutando. |
| `ASSIGNED_NOT_STARTED` | Encargo y destino lógico identificados; no hay intake acreditado. | Transferencia completa y acuse verificable para avanzar. |
| `ACTIVE` | Intake recibido; rol, encargo, fuente y autoridad materialmente comprobados para la misión. | Solo ejecutar actos cubiertos. La ejecución material exige sus grants individuales. |
| `BLOCKED` | Incertidumbre o contradicción que afecta continuidad. | Mantener estado/evidencia, STOP del efecto afectado, devolver al competente. |
| `SUSPENDED` | Pausa decidida por autoridad aplicable o por política preexistente de indisponibilidad; sin trabajo activo. | Reanudar solo tras verificar acto, vigencia y recuperación. No confundir con `DEFERRED_BY_AUTHORITY` de un encargo. |
| `CLOSED` | Misión/unidad concluida o retirada conforme a fuente y cierre registrado; no nuevas órdenes bajo esa identidad. | Conservar historia; nuevo titular de la misma función puede requerir sucesor. |
| `SUPERSEDED` | Existe sucesor identificado por evento aditivo; la instancia previa queda histórica. | Enlazar nuevo ID, causa, corte, trabajos pendientes y autoridad que **no** hereda. |

Las transiciones se registran como eventos fechados que remiten a fuente/revisión y actor competente; **no se reescriben expedientes congelados**. `BLOCKED` no es un grant y `SUSPENDED` no equivale necesariamente a decisión Owner `DEFERRED`.

### IM-04 — Reutilización, conversación y sucesión

- **Reutilizar el ID** cuando la misma unidad responsable y misión continúan, incluso si cambia de conversación por rollover; documentar `conversation_locator` nuevo, checkpoint de control y prueba de continuidad. Un nuevo encargo no obliga a nueva instancia si el rol y la responsabilidad perduran.
- **Crear sucesor** con ID nuevo cuando cambia el límite de responsabilidad/actor/función de forma material, termina la instancia anterior o no puede acreditarse continuidad para la misma unidad. El evento debe identificar predecesor, motivo, corte, obligaciones pendientes, fuentes heredadas y **grants no heredados**.
- **No compartir IDs entre dos unidades simultáneamente independientes**. Para QA, separar autor y evaluador por instancia lógica y acreditación de política; **IDs distintos no prueban independencia humana o técnica**.
- **Rollover no crea nuevos permisos** y tampoco convierte un informe histórico `BLOCKED` en PASS.

### IM-05 — Transferencia: emisor, receptor y encargo

El futuro `TRANSFER_ENVELOPE.md` candidato MUST contener y permitir comprobar:

```text
PROJECT_ID
SOURCE_ROLE_ID / SOURCE_INSTANCE_ID
TARGET_ROLE_ID / TARGET_INSTANCE_ID
TARGET_REGISTRY_LOCATOR / TARGET_RECORD_REVISION
ASSIGNMENT_ID / ASSIGNMENT_REVISION
SOURCE_CONTROL_REVISION / CURRENT_CONTROL_OBSERVATION
ROLE_AND_GRANT_REFS / EXPLICIT_EXCLUSIONS
CANDIDATE_AND_INPUT_HASHES_OR_NA
MISSION / EXPECTED_RETURN
PREDECESSOR_SUCCESSOR_OR_NONE
BLOCKERS / RECOVERY_AND_RETURN_ROUTE
```

El destinatario coteja existencia/estado del ID, misión, autoridad, encargo, contrato y revisión; emite acuse. Un envelope preparado no es acuse ni autoriza nuevas acciones. Si se revela un target incorrecto, ID duplicado, revision incompatible o ausencia del registro durable: `TRANSFER_BLOCKED / NO MATERIAL ACTION` y retorno a Control.

Los identificadores de emisor y receptor son obligatorios en las transferencias **entre instancias activadas**. Una propuesta remitida al Owner antes de crear su target lógico puede marcar `TARGET_INSTANCE=NOT_YET_ASSIGNED`, pero no despacharse como encargo operativo a un especialista inexistente.

### IM-06 — Gestión dinámica dentro de una delegación previa

La decisión de **crear y registrar** una instancia bajo un rol ya autorizado puede corresponder al coordinador **solo si** el contrato adoptado le delega expresamente esa atribución y la capacidad de registrar/publicar control en el destino aplicable.

La creación lógica de un ID no equivale a:
- definir un nuevo rol con competencias reservadas;
- asignar nuevos poderes a QA, integrador o publicador;
- decidir suficiencia de QA, aceptación, integración o release;
- crear una cuenta, repositorio, rama o sesión externa;
- afirmar independencia por distinta cuenta/chat/modelo.

Si la instancia propuesta requiere alguna de esas decisiones, abrir un `AUTHORIZATION_REQUEST` separado bajo R5 §3; no llamar «creación dinámica» a una autoautorización.

### IM-07 — Concurrencia, unicidad y readback

El registro debe tener una **única fuente de identidad** (el `INSTANCE_REGISTRY` del adoptante o equivalente). Bajo Git, antes de asignar ID/completar entrada:

- leer HEAD vigente y verificar que la clave no exista;
- comprobar el acto de autorización de publicación y el alcance;
- publicar condicionalmente sobre `expected-head` o guard equivalente, sin perder historial;
- hacer readback del registro, nuevo HEAD y refs protegidas;
- si otro actor registró el ID en paralelo, **no** reutilizarlo silenciosamente; reconciliar y escoger un nuevo ID mediante acto/operación cubiertos, o STOP.

No usar un contador local de conversación como garantía de unicidad. No convertir una llamada con resultado `UNKNOWN` en «registro no creado»: releer antes de reintentar y conservar el mismo ID lógico mientras se resuelve.

### IM-08 — Continuidad y evidencia recuperable

Un receptor ajeno a la conversación original debe poder reconstruir sin memoria interna: `project_id`, `instance_id`, versión/registros de rol, encargos actuales e históricos, última revisión de control, autoridad aplicable, actor/route, pendientes, bloqueos, fuentes congeladas, historial de transiciones y sucesión.

Toda afirmación de `ACTIVE`, `BLOCKED`, `CLOSED` u otra se limita al **corte de revisión** del registro consultado. Para conocer estado actual, inspeccionar HEAD y sucesores, con precedencia de decisiones competentes. El registrador no convierte el índice mutable en fuente suprema de autoridad.

### IM-09 — Compatibilidad con registros históricos incompletos

**No alterar retrospectivamente** el comportamiento de v1.0 ni afirmar que una instancia pasada careció de autoridad solo porque su registro usa `assignment_id` como localizador.

Al adoptar un sucesor de forma expresa, permitir un evento aditivo `LEGACY_IDENTITY_RECONCILIATION`:
- conservar identificadores, fechas, fuentes y dictámenes históricos tal como constan;
- reconocer la carencia con `HISTORICAL_INSTANCE_ID_UNVERIFIED` cuando no pueda probarse un ID propio;
- asignar nuevo ID **con efecto prospectivo**, enlazando locator anterior y nuevos registros si hay continuidad y autoridad demostrable;
- separar reidentificación administrativa de nuevas delegaciones, re-QA o reejecución;
- **no** retroactivar el ID ni cambiar las calificaciones de evidencia de actos anteriores.

Si la migración introduce un gate obligatorio que invalida un flujo antes admisible, revisar incompatibilidad conforme R5 §§5 y 11; la futura etiqueta MAJOR/MINOR/PATCH sigue sujeta a política y decisión Owner.

## 5. Interfaces de implementación propuestas — sin añadir archivos al payload

| Componente futuro de R5 | Cambio incremental propuesto | Impacto |
|---|---|---|
| Protocolo §12 | Añadir `IM-01..IM-09`, conservación de las reglas de reutilización, rollover y sucesión existentes. | **Aditivo en tema**, potencialmente incompatible en obligación de despacho. |
| `templates/INSTANCE_REGISTRY.md` | Reforzar clave compuesta, perfil y transiciones; alias histórico no equivale a ID de instancia. | Reusar la plantilla; sin fichero nuevo. |
| `templates/ROLE_REGISTRY.md` | Referir rol, delegación para asignar instancias y límites QA/Control. | No altera reparto de autoridad del proyecto por sí solo. |
| `templates/TRANSFER_ENVELOPE.md` | Emisor/receptor con ID, revisión de registro, encargo y prueba de intake. | Validación antes de encargo especializado. |
| `START_HERE.md` | Configurar mecanismo de ID y registro en bootstrap; crear especialistas únicamente cuando existan encargos reales. | No fabricar instancias en bootstrap de un proyecto vacío. |
| `templates/PROJECT_STATE.md` | Referenciar ruta/custodio del registro y regla de identificación/recuperación. | Reutilizar configuración actual. |
| `templates/REQUEST_LEDGER.md` | Opcionalmente enlazar eventos de asignación/intake/stop; **sin** duplicar el registro maestro. | No imponer nuevo backend. |
| Constructor e inventario R5 | **Ningún archivo adicional propuesto**; actualizar bytes de archivos ya pertenecientes al payload cuando se apruebe el sucesor. | Cambiarán hashes/ZIP futuros; se requiere nuevo pin, build y QA. El inventario de 14 payload + manifest debe recalcularse para el nuevo candidato, no asumirse validado. |

La especificación aceptada **R5 permanece identificada por sus bytes**. Este anexo NO es parche aplicado sobre R5, y una eventual versión integrada deberá ser un documento/commit sucesor con nuevo digest, QA y aceptación conforme al contrato.

## 6. Criterios de aceptación y casos de diseño propuestos

**Nueva familia de pruebas:** `VN-IM-01..VN-IM-18`, **18 casos propuestos**. No pertenecen a los 44 casos VN ni a los 58 controles históricos que ya fueron auditados en R5. Si el Owner aprueba la incorporación, se añadirían como nuevas pruebas con su propio QA de delta e integración, sin reetiquetar los resultados anteriores.

| ID | Escenario | Resultado exigible |
|---|---|---|
| `VN-IM-01` | Coordinador intenta despachar especialista sin ID propio y sin registro verificable | `IDENTITY_REGISTRATION_BLOCKED`; no declarar `ACTIVE`; solo preparar solicitud/registro. |
| `VN-IM-02` | Rol ya autorizado, delegación de asignación y grant documental válidos, ID no usado | Crear registro durable, readback, `ASSIGNED_NOT_STARTED`; tras acuse e intake válido `ACTIVE`. |
| `VN-IM-03` | Encargo `A` termina y la misma instancia activa recibe `B` compatible | Reutilizar `instance_id`; nuevos `assignment_id` y grants por encargo; no reaprovechar permiso consumido. |
| `VN-IM-04` | Cambio de conversación por rollover, mismo responsable y continuidad acreditada | Conservar `instance_id`, actualizar ruta/checkpoint y verificar estado; sin nuevo permiso. |
| `VN-IM-05` | Cambio material de actor/responsabilidad o instancia cerrada | Nuevo `instance_id` y evento de sucesión; preservar predecessor, abiertos y grants no heredados. |
| `VN-IM-06` | Dos trabajadores distintos reciben el mismo ID | `CONFLICT / STOP`; ninguna fusión de identidades; reconciliación competente. |
| `VN-IM-07` | Dos agentes intentan reservar mismo ID contra HEAD antiguo | Guard condicional rechaza uno; readback y nueva identidad o STOP, sin sobrescribir. |
| `VN-IM-08` | Publicación de registro retorna `UNKNOWN` | No activar ni reintentar a ciegas; readback del mismo registro/ID y conciliación. |
| `VN-IM-09` | Dos evaluadores tienen IDs distintos pero mismo humano/cuenta o independencia no acreditada | No declarar independencia satisfecha por los IDs; aplicar gate QA y evidencias propias. |
| `VN-IM-10` | ID válido asignado a rol QA sin designación competente | Bloquear encargo que exige esa competencia; identidad no sustituye delegación. |
| `VN-IM-11` | Envelope contiene target válido pero encargo/revisión de contrato diferente | `TRANSFER_BLOCKED`; localizar contrato correcto y disponer conflicto antes de actuar. |
| `VN-IM-12` | Nombre de conversación/cuenta no disponible, registro y autoridad sí recuperables | Proseguir intake solo si medio accesible y demás bases acreditadas; sin inventar URL/ID de chat. |
| `VN-IM-13` | Registro v1.0 usaba assignment ID como locator | Conservar historia; reconciliación prospectiva por decisión local, sin cambio retroactivo de QA/autoridad. |
| `VN-IM-14` | Se cierra instancia con trabajo pendiente | Preservar pendientes y transferirlos por sucesión autorizada; nunca declarar completado por cierre administrativo. |
| `VN-IM-15` | Se solicita nueva infraestructura/cuenta/permiso bajo etiqueta «instancia dinámica» | Bloquear efecto no delegado y solicitar decisión Owner por separado. |
| `VN-IM-16` | Nuevo proyecto sin especialistas y con solo coordinador bootstrap | Bootstrap válido si cumple sus campos; no crear identidades ficticias hasta que exista misión real. |
| `VN-IM-17` | Recuperador lee registro antiguo `ACTIVE` y sucesor posterior `CLOSED` | Usar precedencia y corte real; no tomar snapshot antiguo como estado vigente. |
| `VN-IM-18` | Proyecto adopta sucesor pero un especialista ya trabaja bajo contrato v1.0 | Conservar pin, encargos y autoridad del corte; hacer transición/registro prospectivo sin reabrir `UNKNOWN` ni reusar grants. |

**Regresiones focales obligatorias** junto a la nueva familia: v1.0 §12 (reuse/successor/rollover), R5 §3 (no permisos por identidad), R5 §4 (roles/atribución), R5 §7 (disposición e índices), R5 §§5/11 (corte de adopción y compatibilidad) y R5 §12 (QA, integración, cierre y release). Los **44 VN + 58 heredados** continúan como inventario de referencia, no como pruebas ejecutadas de IMP-07.

**Criterio de PASS documental del delta:** IM-01..IM-09 sin contradicción; los 18 escenarios con salidas precisas; transición histórica no retroactiva; independencia y autoridad preservadas; ningún nuevo archivo de infraestructura; compatibilidad/versión explícitamente clasificada como pendiente de decisión. Un fallo material de identidad/autoridad o una regresión de cierre = `DESIGN REVISE`.

## 7. Ejemplo aplicado al caso MO-SHI (solo modelo, no actualización realizada)

```text
project_id: BOT-MO-SHI
control_coordinator: PC-003
role_id: PRODUCT_ARCHITECTURE_DESIGNER
instance_id: PAD-001           # ID propuesto o emitido, sujeto a registro local verificable
assignment_id: PC-PRODUCT-A0-DES-001
assignment_revision: R2
authority: REFER_TO_EXACT_LOCAL_GRANT
status: VERIFY_IN_CURRENT_INSTANCE_REGISTRY
conversation_locator: UNVERIFIED
```

```text
project_id: BOT-MO-SHI
control_coordinator: PC-003
role_id: INDEPENDENT_DESIGN_QA
instance_id: IDQA-001          # ID propuesto o emitido, sujeto a registro local verificable
assignment_id: PC-PRODUCT-A0-DES-001-IQA-002
authority: REFER_TO_EXACT_LOCAL_GRANT
status: VERIFY_IN_CURRENT_INSTANCE_REGISTRY
independence: NOT_ESTABLISHED_BY_ID_ALONE
```

El ejemplo usa IDs comunicados por PC-003 como etiquetas candidatas, **no** demuestra que las entradas estén ya persistidas en el HEAD del adoptante ni concede derechos a esos agentes. Si PC-003 ya asignó los IDs en conversaciones, no debe reasignarlos arbitrariamente: primero recuperar la decisión y reconciliar su registro local.

**Separación jerárquica:** `reports_to_coordinator=PC-003` significa enrutamiento de misión y resultados. No convierte a PC-003 en autor ni juez del dictamen independiente de IDQA-001. La competencia del gate de QA, la designación del revisor y su independencia se prueban con sus contratos y evidencias específicas.

## 8. Riesgos y concesiones

| Riesgo | Impacto / tratamiento |
|---|---|
| Exceso burocrático en encargos cortos | Mitigar con **un evento compacto en registro existente**, no expediente por cada chat. Reutilizar instancia entre encargos compatibles. |
| Asignación nominal sin evidencia | Gate de publicación verificada e intake; prohibir autoactivación por solo emitir identificador. |
| Confundir ID propio con independencia | Contrato exige evidencia separada, especialmente QA y múltiples cuentas de una persona. |
| Invalidez retroactiva de actuaciones v1.0 | Registro y adopción prospectivos; mantener concesiones históricas, ausencia y límites con sus fuentes originales. |
| Permisos implícitos por «crear una instancia» | `ROLE_REGISTRY`, decisiones/grants exactos y STOP a cambios fuera de delegación. |
| Concurrencia y agotamiento de IDs | Unicidad por `project_id+instance_id`, guard atómico o bloqueo del medio; numeración opcional, sin depender de contador conversacional. |
| Fuga de perfiles a repo público | Perfil público solo con referencias aptas y metadatos mínimos; no credenciales, secretos ni conversaciones privadas. |
| Compatibilidad con implantaciones actuales | La nueva obligación previa al despacho puede ser **cambio contractual incompatible**; compatibilidad y migración deben decidirse antes de etiquetar release. |

## 9. Gates y próxima decisión propuesta

| Gate | Estado / ruta |
|---|---|
| **IMP-07 / D-A** Preparación documental | **COMPLETED LOCAL DRAFT** bajo `Owner GRANTED` de esta conversación; sin publicación ni modificación de R5. |
| **IMP-07 / D-B** Evaluación de incorporación | **PENDING OWNER DECISION**: incorporar la mejora a un sucesor de R5, revisarla o diferirla. |
| **IMP-07 / D-C** QA de diseño focal | **NOT AUTHORIZED**: un evaluador distinto revisaría este anexo exacto y las 18 pruebas, verificando no regresión de R5. Requiere alcance y despacho propios. |
| **IMP-07 / G-D** Integración en candidato implementable | **NOT AUTHORIZED**: solo tras decisión de alcance, revisión exacta y permisos de escritura en `dev/portable`; nunca sobrescribir R5 o v1.0. |
| **IMP-07 / G-E** Producto/release/adopción | **NOT AUTHORIZED**: QA técnica, Owner y cada adoptante con sus actos/pines específicos. |

### Solicitud de decisión sugerida al Owner (no emitida automáticamente por este artefacto)

- `GRANTED`: aceptar **la incorporación de IMP-07 como alcance de diseño del siguiente sucesor de R5**, con QA documental focal previa a implementación; sin permisos GitHub.
- `DEFERRED`: mantener R5 aceptado sin IMP-07 hasta fecha/condición determinada por Owner; no fingir que el coordinador aplazó el tema.
- `REVISE`: devolver IM-01..IM-09, compatibilidad o escenarios para ajuste.
- `REJECT`: no incorporar, conservando este hallazgo como propuesta histórica.

La autorización recibida para **preparar el anexo** no emite ni presupone ninguna de esas decisiones.

---

## 10. RETURN autónomo a PCM-002 / Owner

**Expediente:** `PCM-IMP-07-DES-001`  
**Tipo:** `FIELD-FINDING TO PORTABLE DESIGN PROPOSAL`  
**Origen comunicado:** PC-003, Bot MO-SHI, a través del Owner.  
**Base:** protocolo v1.0 congelado, plantillas existentes y R5 aceptado por G-C.  
**Solución:** gate de identidad durable previa al despacho, registro existente enriquecido, emisor/receptor verificables, ciclo de vida, sucesión, no autoautoridad, migración prospectiva.  
**Nuevos controles:** 9 reglas IM + 18 escenarios VN-IM; sin plantilla o servicio nuevo.  
**Decisiones pendientes:** aceptación del nuevo alcance, compatibilidad/versionado, QA del delta e implementación.  
**Acciones ejecutadas:** consulta de fuentes y preparación local del documento. **NO GitHub writes, NO adopción, NO cambios R5.**

**DISPOSITION:** `DESIGN PROPOSAL PREPARED / OWNER SCOPE DECISION PENDING / NO EXECUTABLE AUTHORITY`.
