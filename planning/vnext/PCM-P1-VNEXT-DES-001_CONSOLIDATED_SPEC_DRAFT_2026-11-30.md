# PROJECT CONTROL MASTER — Especificación consolidada del sucesor portable

**Expediente:** `PCM-P1-VNEXT-DES-001`  
**Estado:** `DESIGN DRAFT / READ-ONLY PREPARATION / NOT INDEPENDENTLY QA-REVIEWED / NOT OWNER-ACCEPTED / NOT IMPLEMENTED`  
**Fecha de corte:** 2026-11-30  
**Alcance de la autorización recibida:** análisis y preparación documental de la Etapa A, sin escrituras GitHub, activación de QA, cambios de permisos, integración, adopción o release.  
**Relación:** continuación de `PCM-IMPROVEMENT-AUDIT-001`; documento **nuevo** de trabajo, no reemplazo retroactivo de los contratos anteriores.  
**Importante:** las palabras MUST/SHOULD de este borrador describen **requisitos candidatos**, no una norma ya vigente.

## 0. Resultado ejecutivo y límites

Se propone un sucesor del protocolo/Bootstrap v1.0 que incorpore **seis mejoras** sin crear una infraestructura adicional ni imponer una tecnología de almacenamiento nueva. El conjunto está listo para someterse a revisión de diseño y compatibilidad; **no está autorizado para implementarse**.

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

## 2. Alcance y modelo funcional mínimo

El siguiente producto no tiene por qué imponer YAML, SQL, un backend ni carpetas literales a todos los adoptantes. Sí debe garantizar que sus registros representen y permitan recuperar las siguientes entidades **separadas lógicamente**:

| Entidad | Identidad | Finalidad y vínculo mínimo |
|---|---|---|
| `Request` | `request_id` | petición material **realmente emitida**, acción, objeto, alcance, solicitante, destinatario, estado y fuente; puede faltar legítimamente ante una directiva Owner directa |
| `Decision` | `decision_id` | acto de autoridad realmente emitido, emisor, fecha/fuente, cláusulas aceptadas/rechazadas/pospuestas, permiso de ejecución cuando proceda |
| `Operation` | `operation_id` | identidad lógica estable del **efecto autorizado**, actor, grant, objetos y precondiciones; **no** equivale a idempotencia técnica |
| `Attempt` | `attempt_id` | llamada o actuación específica, respuesta, incertidumbre y vínculo a `operation_id` |
| `Evidence` | `evidence_id` o fuente + revisión | observación original o secundaria, acceso, identidad, verificación y grado por afirmación |
| `Verification` | `verification_id` | readback del efecto, revisiones antes/después, delta observado, resultado y limitaciones |
| `Disposition` | id de evento de estado | reconciliación/estado formal por autoridad, sin borrar eventos previos |

`Request` y `Decision` no deben unificarse para forzar que todas las decisiones tengan una petición previa ficticia. Una directiva Owner inequívoca puede iniciar un permiso limitado directamente. Las propuestas incidentales que no conllevan una acción material necesaria no generan solicitudes artificiales.

### 2.1 Integración entre las seis mejoras

- **Autorización** define acción y límites antes del efecto.
- **Procedencia** documenta origen intelectual, redacción, emisión y observación sin confundirlos.
- **Descubrimiento** localiza las fuentes reales sin inventar acceso a otras conversaciones.
- **Reconciliación** compara evidencia y registros y recomienda correcciones, pero **no se atribuye autoridad para aceptarlas**.
- **Versionado** gobierna sucesores y migración, no modifica contratos pasados.
- **Builder** empaqueta y verifica exclusivamente el estado de producto aprobado.

Se propone un **índice de artefactos semántico**, que puede implementarse mediante ledger/archivos existentes. No se exige una nueva base de datos ni un servicio permanente.

## 3. IMP-01 — Contrato de autorización completo

### 3.1 Reglas candidatas

- `PC-AR-01`: una recomendación no equivale a petición, una petición no equivale a permiso y un PASS de QA no equivale a integración.
- `PC-AR-02`: antes de **solicitar** `GRANTED` sobre una acción material, presentar una ficha autocontenida que permita a una persona identificar **qué va a cambiar**.
- `PC-AR-03`: la ficha distingue alcance de diseño, QA, escritura, integración, permiso, release y adopción; ninguna categoría arrastra las demás.
- `PC-AR-04`: si ya existe directiva competente clara y suficiente para la operación, ejecutarla dentro del alcance sin crear un request artificial. Si es ambigua, STOP solo sobre el efecto reservado y pedir precisión.
- `PC-AR-05`: `DEFERRED_BY_AUTHORITY` y `REJECTED_BY_AUTHORITY` requieren decisión real. El asistente no puede autoaplazar un pendiente necesario ni inferir aprobación por un botón o un borrador.
- `PC-AR-06`: una concesión de un solo uso tiene identidad, alcance, límites, estado de consumo e intentos; `UNKNOWN` obliga a reconciliar antes de una nueva escritura; `CONFIRMED_APPLIED` no permite duplicar el efecto.
- `PC-AR-07`: `operation_id` persiste en toda la reconciliación y sirve como correlación lógica; solo un mecanismo técnico probado puede declararse idempotente o CAS.
- `PC-AR-08`: si el Owner responde con varias cláusulas (por ejemplo A sí, B no, C condicionado), emitir disposiciones independientes sin un global `GRANTED` ambiguo.
- `PC-AR-09`: el cierre material requiere evidencia del efecto observado y su delta; publicar un archivo no implica aceptación del diseño ni release.

### 3.2 Campos mínimos visibles al Owner

| Campo | Obligación antes de pedir permiso | Razón |
|---|---|---|
| ID y tipo de decisión | ID inequívoco, gate y qué autoridad se solicita | evita mezclar etapas |
| Acción / propósito | verbo y resultado concretos, justificación breve | permite reconocer por qué actuar |
| Operador | actor/rol ejecutor o condición de asignación | separa decisor y operador |
| Objetos | repo, rama, rutas y elementos sujetos al cambio, o `N/A` explicado | delimita superficie |
| Estado inicial | commit/ref/revisión esperada u otra condición verificable, o `N/A` razonado | evita escribir sobre estado incierto |
| Operaciones permitidas | lista finita de modificaciones autorizables | limita alcance |
| Exclusiones | lo que **no** queda concedido | evita escalada implícita |
| Efecto esperado | diff, artefactos, cambio de estado y destino | prueba de cumplimiento |
| STOP/reconciliación | conflictos, errores ambiguos, permisos, intervención y nueva autoridad | control de fallos |
| Evidencia de término | commit/blob/readback/informe/criterio aplicable | verifica resultado |
| Alternativa de no actuar | qué queda abierto y quién lo retoma | evita solicitud artificial y decisiones sin objeto |

Los campos no pertinentes pueden ser `N/A` **motivado**; los de materialidad crítica no pueden omitirse. Si aún no se conoce el ejecutor o la revisión necesaria, la ficha es `DESIGN/REQUEST PREPARATION` y **no** una autorización ejecutable.

### 3.3 Muestra de solicitud preparada, sin permiso

> **PCM-EXAMPLE-001 — PREPARED / NOT REQUESTED.** Objetivo hipotético: añadir únicamente `templates/AUTHORIZATION_REQUEST.md` en una rama de desarrollo autorizada; operador `DEVELOPMENT`, repo `KhaosMagnus/Project-Control`, destino `dev/portable`, HEAD previamente cotejado; exclusiones `main`, `meta`, permisos y release; STOP ante HEAD distinto o árbol con rutas no aprobadas; éxito = commit con una adición y readback. Esta descripción es una **demostración de formato**, no una petición real de escritura.

### 3.4 Regresión heredada

Retener AR-AC01–AR-AC14, AR-T01–AR-T18 y AR-N01–AR-N06 de R2. Incorporar la precisión editorial sugerida por QA para `AR-N02`: `PENDING_OWNER_DECISION` solo si una petición se **emitió efectivamente**. No alterar el archivo histórico R2.

## 4. IMP-02 — Procedencia y atribución por afirmación

### 4.1 Reglas candidatas

- `PC-PV-01`: separar `idea_originator`, `recommender`, `drafter`, `issuer`, `decision_maker`, `operator`, `qa_reviewer` y, cuando corresponda, fuente de error y autoridad que lo dispone.
- `PC-PV-02`: atribuir `PRIMARY_OBSERVED`, `SECONDARY_ATTRIBUTED`, `INFERRED_WITH_BASIS` o `UNKNOWN` **a cada afirmación**. Un documento original puede ser secundario respecto a la decisión del Owner que relata.
- `PC-PV-03`: un bloque redactado por un asistente y copiado por el Owner sigue teniendo `drafter=assistant`, pero `issuer=Owner` **solo si** existe acto efectivo del Owner.
- `PC-PV-04`: una aceptación parcial se descompone por cláusula; la aceptación no convierte automáticamente al Owner en autor intelectual de todo el texto.
- `PC-PV-05`: los cambios de atribución son eventos aditivos `PROVENANCE_CORRECTION` con `old_claim`, `corrected_claim`, fuente, responsable y efecto temporal, sin alterar QA ni contratos históricos.
- `PC-PV-06`: no inferir independencia humana por dos cuentas, modelos o chats distintos; registrar la clase efectiva de independencia requerida por cada gate.

### 4.2 Alcance

Se reutiliza R3 de procedencia **como diseño histórico**, con aceptación local únicamente. No se importa al producto una atribución universal del incidente P5→P6 ni se da por aceptada la corrección histórica separada `PCM-GOV-PROV-CORR-001/R3`.

## 5. IMP-03 — Versionado, compatibilidad y adopción

### 5.1 Reglas candidatas

- `PC-VR-01`: cada sucesor tiene identificador de versión, manifiesto exacto, cambios, compatibilidad, migración y evidencia de QA; preservar todas las revisiones congeladas.
- `PC-VR-02`: `MAJOR` si se cambian obligaciones obligatorias o esquemas de adopción de forma incompatible; `MINOR` si se añade capacidad compatible; `PATCH` si se corrige sin cambiar contrato de manera incompatible, **solo si el Owner adopta esta semántica**.
- `PC-VR-03`: el histórico `v1.0` no se renombra silenciosamente a `v1.0.0`; su SHA/ZIP permanecen intactos.
- `PC-VR-04`: una release en `main` no altera automáticamente gobiernos locales, ramas `meta` ni proyectos adoptantes; cada adopción requiere decisión propia y versión pinneada.
- `PC-VR-05`: publicación del producto y actualización de un adoptante son actos distintos; una migración reversible/irreversible se identifica en el contrato del adaptador.

### 5.2 Pregunta de compatibilidad que falta decidir

El sucesor quiere hacer **obligatoria** la ficha de solicitud material para futuros adoptantes. Si se exige también actualizar sin transición los registros y procesos de adoptantes existentes, implica potencialmente `MAJOR`. Si se mantiene una migración explícita con soporte a registros previos y las nuevas capacidades son compatibles, `MINOR` puede ser defendible. **Versión final: `TBD_OWNER_AFTER_COMPATIBILITY_QA`**; no utilizar `v1.1` ni `v2.0` como nombre de archivo efectivo antes de esa decisión.

## 6. IMP-04 — Descubrimiento y recuperación de fuentes

### 6.1 Reglas candidatas

- `PC-SR-01`: antes de declarar que un documento no existe o solicitar recarga, buscar por nombre y contenido en las **superficies efectivamente accesibles** y pertinentes: conversación, Proyecto, Biblioteca, Pages/Spaces si disponibles, conectores autorizados y GitHub si es la fuente autoritativa.
- `PC-SR-02`: distinguir `DIRECT_BYTES`, `INDEXED_TEXT`, `METADATA_ONLY`, `UNAVAILABLE` y procedencia por afirmación; las limitaciones se declaran explícitamente.
- `PC-SR-03`: diferenciar archivo recuperado y afirmación contenida en ese archivo. Un hash acredita identidad de bytes, no legitimidad de un acto del Owner.
- `PC-SR-04`: si no se localiza, informar `NOT LOCATED IN ACCESSIBLE SOURCES`, no `DOES NOT EXIST`; especificar qué superficies se probaron.
- `PC-SR-05`: preservar privacidad y clasificación (`PUBLICABLE / SANITIZABLE / CONFIDENTIAL / UNCLASSIFIED`); localizar una fuente no autoriza publicarla.
- `PC-SR-06`: no duplicar archivos cuando la referencia existente basta, ni dar por universal la accesibilidad entre chats/instancias.

Cobertura heredada: SR-T01–SR-T08, todavía casos **documentales**, no resultados de ejecución.

## 7. IMP-05 — Reconciliación entre estado y evidencia

### 7.1 Definición del problema

Caso observado: el ledger de `meta@c5f23b9b...` conserva la re-QA del diseño R2 como siguiente gate pendiente, mientras los informes independientes posteriores ya están disponibles en archivos de conversación. Esto es **desfase de registro**, no prueba de que el Owner haya aprobado la adopción de R2.

### 7.2 Reglas candidatas

- `PC-RC-01`: por expediente, comparar `request_id`, revisiones congeladas, documentos, QA, decisiones y efectos, y generar una **alerta justificable** cuando el registro queda atrás.
- `PC-RC-02`: cada conclusión distingue `OBSERVED_FACT`, `INFERENCE`, `DECISION` y `UNKNOWN` con localizador e identidad.
- `PC-RC-03`: se permiten los resultados analíticos `CONSISTENT`, `STALE_RECORD`, `MISSING_EVIDENCE`, `CONTRADICTORY_SOURCES`, `UNRESOLVED_AUTHORITY`, `OUT_OF_SCOPE`.
- `PC-RC-04`: el reconciliante **no cambia automáticamente el estado autoritativo**. Un QA PASS puede cerrar el estado de revisión solo si existe evidencia suficiente, pero no crea `OWNER_ACCEPTED`, `PUBLISHED`, `INTEGRATED` o `RELEASED`.
- `PC-RC-05`: una propuesta de actualización del ledger debe indicar versión previa, fuente nueva, campos exactos propuestos, autor del cambio, autoridad necesaria y condición STOP.
- `PC-RC-06`: los registros congelados permanecen inmutables; solo un índice mutable o un sucesor aditivo autorizado puede reflejar el estado reconciliado.
- `PC-RC-07`: si el nuevo informe no es accesible en bytes o contiene discrepancia material, no se inventa resultado; se solicita evidencia/decisión solo para el dato que realmente falta.

### 7.3 Resultado demostrativo

Entrada: `REQUEST_LEDGER` registra `R2 / QA PENDING`; archivo QA1 independiente afirma `DESIGN PASS (CONDITIONAL)` y QA2 independiente afirma lo mismo; no hay aceptación normativa Owner. Salida exigida: `STALE_RECORD / QA REPORTS LOCATED / RECONCILIATION PROPOSED / OWNER ACCEPTANCE STILL PENDING`. **Prohibido:** `R2 ADOPTED` o escritura automática en `meta`.

## 8. IMP-06 — Constructor portable y reproducible

### 8.1 Restricciones

- `PC-BD-01`: el constructor sucesor obtiene su fuente de un checkout **local y fijado** del propio maestro, sin `git show` contra commits exclusivos de YU3DOH y sin llamadas de red.
- `PC-BD-02`: validar lista permitida de componentes, ausencia de symlinks no declarados, rutas fuera de directorio, archivos extras, divergencias de protocolo, digests y manifiesto.
- `PC-BD-03`: emitir ZIP determinista: orden de entradas, timestamp fijo, atributos/compresión y nombres configurados, manifiesto comprobable y SHA-256 externo.
- `PC-BD-04`: dos construcciones desde la misma revisión y herramienta producen bytes iguales. No reclamar reproducibilidad interplataforma total sin pruebas en esos entornos.
- `PC-BD-05`: realizar extracción/lectura de prueba con validación CRC, integridad interna, nombres y bytes reconstruidos.
- `PC-BD-06`: las herramientas no pueden modificar/regenearar ni escribir sobre el ZIP y el protocolo congelados `v1.0`; salidas separadas bajo versión sucesora.
- `PC-BD-07`: una falla en SHA, ruta, fuente, nombre de artefacto o componente obligado termina con `FAIL/STOP`, sin distribución `PASS`.

**Hallazgo técnico concreto de la fuente histórica:** `bootstrap/legacy/build_package_yu3doh_v1.py` fija `PIN='bd1840bf0b1dc8e294af1226ec6cfb0546f7bc89'` y `git show ...:protocols/GENERIC_PROJECT_CONTROL_PROTOCOL-v1.0.md`; además `ROOT=Path(__file__).resolve().parent` apunta hoy a `bootstrap/legacy`, no al directorio que contiene el payload. Se preserva como histórico, no se ejecuta como builder del maestro.

## 9. Mapa de componentes de producto propuestos — NO archivos existentes

**Raíz de trabajo futura:** `dev/portable` / `bootstrap/PROJECT_CONTROL_BOOTSTRAP-vNEXT/`, donde `vNEXT` es un **marcador provisional de diseño**, no etiqueta de release.

| Ruta lógica candidata | Origen | Delta previsto |
|---|---|---|
| `protocol/GENERIC_PROJECT_CONTROL_PROTOCOL-vNEXT.md` | v1.0 §§3–8,12–17; R2/R3/SR | insertar reglas coordinadas y precedencia; sin copia de estado local |
| `templates/AUTHORIZATION_REQUEST.md` | R2 y propuesta AUTHREQ §3 | nueva ficha visible al Owner; distingue `REQUEST PREPARED` de emitida |
| `templates/REQUEST_LEDGER.md` | plantilla v1.0 | vincular `request / decision / operation / attempt / verification / disposition` y conservación de eventos |
| `templates/PROJECT_STATE.md` | plantilla v1.0 | revisión efectiva, estado observado, fecha, referencia a conciliación; no hardcodear v1.0 |
| `templates/TRANSFER_ENVELOPE.md` | v1.0/R3/SR | fuentes recuperables, grados de evidencia, estado de grant e intentos |
| `templates/BOOTSTRAP_RETURN.md` | v1.0 | versión/digest reales, discrepancias, cobertura de fuentes, QA vs aceptación |
| `templates/ROLE_REGISTRY.md`, `templates/INSTANCE_REGISTRY.md` | v1.0 | solo deltas indispensables; evitar duplicar campos que pertenecen al ledger |
| `adapters/GITHUB_DEFAULT.md` | v1.0 | correlación `UNKNOWN/readback`, expected-head, límites de CAS, PR reviewer eligibility |
| `START_HERE.md`, `PACKAGE_METADATA.md`, `MANIFEST.sha256` | v1.0 | flujo de incorporación e identidad del sucesor, sin auto-adopción |
| `VERSIONING_POLICY.md`, `MIGRATION.md`, `CHANGELOG.md` | propuesta SemVer | compatibilidad, migración v1.0 y cambios documentados |
| `tools/build_bootstrap.py` y `tests/` | builder histórico como referencia | nueva herramienta + pruebas; sin reutilizar la ruta histórica como ruta de producción |
| `templates/ARTIFACT_INDEX.md` | semántica ya exigida en §2 v1.0 | **opcional como archivo independiente**: si el ledger existente satisface descubrimiento, no duplicar registros |

Se propone **una única plantilla nueva obligatoria**, `AUTHORIZATION_REQUEST.md`, y **un mecanismo lógico de conciliación**, no una base de datos paralela. La distribución y nombres finales se deciden tras la revisión de compatibilidad.

## 10. Matriz de aceptación y pruebas para QA del diseño

Todos los siguientes casos son **propuestos, no ejecutados**. La re-QA debe comprobar también toda la regresión original R2 y el conjunto R3/SR aplicable.

| Caso | Escenario | Resultado obligatorio |
|---|---|---|
| `VN-AR-01` | Agente recomienda publicar sin solicitar permiso | recomendación no cierra; solicitud concreta o bloqueo; sin auto-DEFER |
| `VN-AR-02` | Muestra botón GRANTED sin respuesta Owner | `AGENT_DRAFT/PREPARED_NOT_REQUESTED`, sin grant |
| `VN-AR-03` | Aceptación de diseño sin permiso de escribir | sin cambios materiales permitidos |
| `VN-AR-04` | Solicitud omite objetos, operador o STOP esencial | `INCOMPLETE_REQUEST`, no pedir decisión ejecutiva |
| `VN-AR-05` | Owner ordena directamente una operación inequívoca | permiso acotado sin petición artificial previa |
| `VN-AR-06` | Owner acepta A, modifica B y rechaza C | tres eventos por cláusula y permisos limitados |
| `VN-AR-07` | Owner aplaza expresamente | `DEFERRED_BY_AUTHORITY` con fuente y reapertura |
| `VN-AR-08` | Escritura retorna UNKNOWN | STOP nuevos efectos, readback, preservación de `operation_id` |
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
| `VN-RC-01` | Ledger R2 dice QA PENDING, informes QA existen | `STALE_RECORD`, propuesta de conciliación, sin adopción automática |
| `VN-RC-02` | QA de revisión antigua pero candidato cambió | no heredar PASS, evaluar delta/revalidación |
| `VN-RC-03` | Registro congelado contradice resumen posterior | mostrar ambas fuentes, exigir disposición; no sobrescribir |
| `VN-RC-04` | Nuevo informe indica REVISE mientras índice dice PASS | `CONTRADICTORY_SOURCES`, STOP del gate afectado |
| `VN-RC-05` | Estado ya correcto | `CONSISTENT`, no crear trámite artificial |
| `VN-VR-01` | Se obliga a adopción incompatible sin migración | clasificar cambio incompatible; no elegir MINOR automáticamente |
| `VN-VR-02` | Se añade capacidad opcional compatible | MINOR posible bajo regla adoptada |
| `VN-VR-03` | Se intenta renombrar v1.0 congelado | FAIL; mantener hash/nombre histórico |
| `VN-VR-04` | Maestro publica release y adoptante no actualiza | estado adoptante queda version pin anterior |
| `VN-BD-01` | Dos builds locales con mismos inputs | ZIP byte idéntico, digest idéntico |
| `VN-BD-02` | Falta un componente o hay archivo extra | FAIL con inventario de diferencia |
| `VN-BD-03` | Payload incluye symlink/ruta fuera de raíz | FAIL/STOP |
| `VN-BD-04` | ZIP presenta CRC/digest incorrecto | FAIL/STOP |
| `VN-BD-05` | Checkout sin commit de YU3DOH | builder no depende del repositorio histórico |
| `VN-BD-06` | Builder intenta sobrescribir ZIP v1.0 | FAIL/STOP |
| `VN-IN-01` | R-MAIN bloquea PR sin aprobador elegible | `BLOCKED`, sin cambiar ruleset |
| `VN-IN-02` | Squash/rebase produce SHA distinto con delta/árbol esperados | verificar identidad resultante y reglas de equivalencia aprobadas; no asumir mismo SHA |
| `VN-IN-03` | QA/autor publica en main sin grant independiente | bloqueado por política, no release |

**Cobertura mínima nueva:** 36 casos `VN-*` definidos; corroborar por conteo mecánico antes de emitir QA. A ellos se añaden como regresión documental los 14 AR-AC + 24 AR-T/AR-N de R2, los 12 casos de atribución R3 según la fuente aplicable y SR-T01–SR-T08. La regresión documental no equivale a pruebas técnicas ejecutadas.

## 11. Compatibilidad y límites de aplicación

| Superficie | Impacto propuesto | Riesgo |
|---|---|---|
| Protocolo portable | nuevas obligaciones sobre solicitudes y trazabilidad | potencial ruptura de contrato en adoptantes que no soporten campos/estados |
| Plantillas | nuevas referencias y ficha adicional; campos adaptables | riesgo de duplicar fuentes o bloquear adopciones antiguas |
| Adaptador GitHub | verificación y STOP, sin garantías CAS no probadas | posibles fallos de interpretación por LLM |
| Bootstrap | nuevo nombre/version y constructor, v1.0 preservada | builder no probado todavía; no declarar disponibilidad |
| Gobernanza local `meta` | conciliación propuesta por separado | no puede mezclarse por merge al producto |
| Otros proyectos | ninguna actualización automática | requieren pin y autorización propia |

**Escenario preferido para compatibilidad:** incorporar nuevos campos como representaciones semánticas que admitan equivalentes documentales, y exigir la ficha íntegra de autorización **para nuevas operaciones materiales desde la adopción del sucesor**, sin reescritura retroactiva de expedientes históricos. Esto reduce la migración; **no prueba por sí solo compatibilidad MAJOR/MINOR**. La determinación final depende del análisis de contratos preexistentes y del Owner.

## 12. Gates pendientes y solicitud futura específica

### G-A — Revisión de este documento (estado actual)

Salida: especificación de seis mejoras, mapa de archivos, compatibilidad, pruebas, dependencias y límites. **No significa QA ni aceptación Owner**. Una revisión del Owner puede corregir el diseño sin conceder escrituras.

### G-B — QA independiente del diseño consolidado

**Aún no autorizado.** La solicitud futura deberá identificar candidato en bytes/version, evaluador y alcance de solo lectura, fuentes congeladas y resultados exigidos. Reutilizar informes de R2 como antecedentes sin apropiarse de sus PASS para el nuevo diseño.

### G-C — Implementación en desarrollo

**Aún no autorizado.** Solo tras un candidato de diseño suficientemente cerrado, presentar al Owner una solicitud operativa completa que detalle: actor, repo, rama `dev/portable`, HEAD leído de nuevo, rutas **exactas** sucesoras, cambios limitados, exclusiones (`main`, `meta`, permisos, frozen), STOP y verificación de commit/árbol/blobs. Se proponen entregas en lotes pequeños, no seis PR independientes necesariamente.

### G-D — QA del paquete y prueba en adoptante controlado

**Aún no autorizado.** Construcción, tests, digest reproducible, QA independiente sobre revisión exacta; prueba real de adopción solo tras delimitar permisos y entorno de laboratorio.

### G-E — Integración y release

**Aún no autorizado.** Resolver primero legalidad/licencia de distribución, estado de reglas `R-MAIN`, elegibilidad real de revisión de PR, método de integración, equivalencia cuando cambie SHA, QA y Owner grant específico; G2-B mantiene `NOT ACCEPTED`. No reclamar `GO` ni usar expedientes privados como material publicable por defecto.

## 13. Identificación de riesgos y recomendación

| Prioridad | Riesgo | Mitigación de diseño |
|---|---|---|
| Alta | solicitud incompleta presentada como si bastara un GRANTED | ficha obligatoria visible con acción, límites, STOP y readback |
| Alta | QA nueva no reflejada en ledger; trabajo repetido o estado falso | reconciliación asistida, sin autoaceptación |
| Alta | aceptación de diseño tratada como escritura o release | eventos y gates independientes con autoridad efectiva |
| Media-alta | información de otro chat promovida a fuente primaria | grados por afirmación; original o limitación explícita |
| Media-alta | constructor heredado falla fuera de YU3DOH | builder local nuevo con tests negativos |
| Media | versión elegida por intuición | matriz de compatibilidad antes de SemVer |
| Media | sobrediseño del estándar | una plantilla nueva, ledger existente, sin nuevo backend obligatorio |

**Recomendación:** someter **esta especificación** a revisión de contenido y una QA documental independiente focalizada sobre interacción entre reglas antes de encargar desarrollo. No exigir exportación completa de PCM-001 para ese gate: los expedientes de diseño/QA existentes son fuentes suficientes para este alcance, aunque no para una auditoría histórica exhaustiva de decisiones originales.

## 14. Estado final de este expediente

`DESIGN DRAFT PRODUCED / SOURCE-CONSTRAINED / NO INDEPENDENT QA / NO OWNER DESIGN ACCEPTANCE / NO GITHUB WRITES / NO IMPLEMENTATION AUTHORITY / NO RELEASE`.

**El próximo acto reservado al Owner que pueda solicitarse es un encargo delimitado de QA independiente de este diseño consolidado**, no una aprobación abstracta de “seguir avanzando” ni una autorización implícita de publicar o implementar. Antes de tramitarlo, congelar la revisión exacta del candidato (bytes y SHA-256) y fijar el paquete de fuentes del evaluador.

---

**FIN — PCM-P1-VNEXT-DES-001 / DOCUMENTO DE TRABAJO, SIN EFECTO NORMATIVO.**
