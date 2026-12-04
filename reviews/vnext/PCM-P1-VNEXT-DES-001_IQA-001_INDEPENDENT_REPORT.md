# Project Control Master — Auditoría independiente del diseño vNEXT

**Encargo** `PCM-P1-VNEXT-DES-001-IQA-001`  
**Corte documental** 2026-11-30  
**Dictamen** `DESIGN REVISE`  
**Alcance** Auditoría documental de solo lectura, con retorno a PCM-002.

## 1. Resumen ejecutivo

El candidato fija una arquitectura viable para un sucesor portable. Usa registros lógicos independientes del almacenamiento, conserva v1.0, trata QA, aceptación e integración como actos distintos y elimina del constructor propuesto la dependencia explícita del objeto Git de YU3DOH. Todavía permite implementaciones incompatibles al decidir quién puede continuar tras un resultado incierto, qué evidencia mueve un gate, qué bytes y rutas puede consumir el constructor y qué autoridad sobrevive al cambiar de protocolo.

Se abren **5 hallazgos HIGH y 3 MEDIUM**. La evaluación de los 36 casos VN da 20 `VERIFIED`, 15 `PARTIAL` y 1 `FAILED`. Los bloqueos proceden del texto y de su contraste con las fuentes congeladas. La futura ejecución de builds, pruebas y verificaciones de un backend es un gate separado. La recomendación es preparar una nueva revisión identificada por bytes, resolver los hallazgos materiales y repetir el QA documental antes de solicitar implementación.

## 2. Evaluador e independencia

**ChatGPT / IQA-001** realizó la auditoría de diseño documental sobre el adjunto íntegro y las fuentes obtenidas por ruta y commit, con evaluación propia de hallazgos y regresiones. La presente revisión documenta la separación de función respecto de la redacción atribuida a PCM-002. El encargo pide una cuenta alterna. Su identidad y la separación humana quedan sin verificar. El informe es evidencia de QA documental para el Owner. El acto de aceptación, la autorización operativa y cualquier cambio de estado del proyecto siguen sus rutas de competencia.

## 3. Fuente, procedencia e integridad

**C** — `PCM-P1-VNEXT-DES-001_CONSOLIDATED_SPEC_DRAFT_2026-11-30.md`, archivo original adjunto. Se leyeron los bytes directamente: **31,095 bytes**, SHA-256 **`0a51733beb9d949a893f96266314be9687efd5eb14c220e9d467785e89a6b1fd`**. Ambos coinciden con el encargo. Las referencias `C:nn` son líneas del adjunto.

Los pines de lectura son `dev/portable@e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6` y `meta/project-control@c5f23b9b1533e616a1593d2b74ae35beb696f026`. Para cada fila se abrieron los bytes desde la ruta y el commit indicados, se recalculó el Git blob SHA-1 y se cotejó con el pin esperado. Los árboles de ambos pines y del commit raíz de main se consultaron como instantáneas históricas.

| Fuente abierta | Git blob verificado | Uso y autoridad |
|---|---|---|
| [S1 — Protocolo genérico v1.0](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/protocol/GENERIC_PROJECT_CONTROL_PROTOCOL-v1.0.md) | `1ac3689c1e811d1594291afee6b2c1c6efd093d0` | Baseline congelado. §§3–8, 12–17 gobiernan autoridad, custodia, concurrencia, QA y adopción. |
| [S2 — Candidato de autorizaciones R2](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/planning/PCM-GOV-AUTHREQ-DES-002_R2_AUTHORIZATION_GATE_CORRECTIVE_CANDIDATE_2026-11-22.md) | `3e817012a1207eec3fe20a058333724b13b20506` | Contraste de regresión expresamente exigido por C §3.4. Su publicación documental consta en L y no es adopción. |
| [S3 — Contrato de procedencia R3](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/records/provenance/PCM-GOV-PROV-DES-003_ATTRIBUTION_CONTRACT_R3_CORRECTIVE_DRAFT_2026-11-20.md) | `9ed659715a47a199df4b21005382c68678958dc8` | Texto congelado del candidato local. Su cabecera histórica se interpreta junto con S3a. |
| [S3a — Constancia de aceptación local](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/records/provenance/PCM-GOV-PROV-R3-ACCEPTANCE-001_LOCAL_OWNER_DECISION_RECORD_2026-11-21.md) | `107aab1f7332849385737655bb171da1b712980a` | Primaria para el texto de la constancia. Secundaria para el acto conversacional del Owner. Aceptación documentada con efecto local y prospectivo. |
| [S4 — Recuperación documental](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/planning/PCM-GOV-RECOVERY-SOURCE-001_PROJECT_LIBRARY_DISCOVERY_CONTROL_2026-11-22.md) | `3b83f096e4d5f2f534db116239fae6bdc76902b2` | Guía local. El original conversacional de la autorización descrita no se abrió. |
| [S5 — Propuesta SemVer](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/proposals/PCM-VERSIONING-001_SEMVER_POLICY_PROPOSAL_2026-11-22.md) | `c03dee5fad56a09113741b0cda33065fff374221` | Propuesta con adopción normativa pendiente. |
| [S6 — Constructor histórico](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/legacy/build_package_yu3doh_v1.py) | `83a580f9d2339e566ea2a2ceddfa98b39f9ef07f` | Texto fuente leído. El script no fue ejecutado. |
| [S6p — Preflight PCM-P1-PREP-001](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/planning/PCM-P1-PREP-001_PORTABLE_BOOTSTRAP_EXTRACTION_READINESS_2026-11-22.md) | `14e2afa2ce8e3d7ecf6fcf14dd87870294c2aafa` | Inventario, recomendación de extracción y gates locales. |
| [L — Ledger del maestro](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/REQUEST_LEDGER.md) | `aea59a8d203107d107a83a0d4b45691f94dcd086` | Líneas 94–100. Publicación documental de R2 y siguiente paso registrado al corte de ese commit. |
| [P8 — Consolidación local de la enmienda unipersonal](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/records/g2b/PCM-001_G2-B_P8_UNI_DUAL_FOCUSED_QA_CONSOLIDATION_AND_OWNER_DECISION_2026-11-20.md) | `9e415e8380d245ffe2f12ffba96e0ef661a3e6b1` | Constata estados al corte y reproduce una decisión preparada. El bloque preparado carece de valor como emisión del Owner. |

**B1 — Snapshot histórico.** Se abrió el [árbol de bootstrap v1.0](https://github.com/KhaosMagnus/Project-Control/tree/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap), incluidos `START_HERE`, metadatos, las seis plantillas, adaptador, manifiesto, ZIP, sidecar y notas de staging. Los blobs de las once rutas del payload coinciden con el inventario S6p. Los diez SHA-256 de los archivos fuente coinciden con `MANIFEST.sha256` (blob `0d84759f07155f17f60993ff9950655b4e54fec5`). El ZIP original tiene 62,955 bytes, blob `13eae102d5aed553d4fb3a023ab77b71601306b2` y SHA-256 `c3c5cb0c896d7e11696948e7677d74ea077a87d27350064b1ad6d521ceb74f6e`, consistente con su sidecar y S6p. Se verificó identidad de bytes, sin extraer el ZIP ni probar CRC o reproducción. `ADAPTER` designa `GITHUB_DEFAULT.md` de este snapshot.

**Grados probatorios.** Se observó directamente que S3a declara la aceptación local de S3. El SHA-256 recalculado de S3, `325bd44c8ab572cd7229219d7f08325e170c0e0797f9025c1abae4abb0a10cad`, coincide con el candidato que S3a identifica. El acto conversacional original y las revisiones relatadas en la constancia conservan grado secundario para este evaluador. L acredita el estado registrado al pin. Los dos informes de re-QA de *autorizaciones* R2 y el anexo, citados en C:43, no venían adjuntos ni se localizaron como originales en la búsqueda accesible. El Git blob y SHA-256 de S2 sí se verificaron. Los supuestos dictámenes posteriores y el cierre de F1–F3 quedan sin confirmación independiente. Las referencias R2 de procedencia se mantienen separadas del candidato R2 de autorizaciones.

## 4. Análisis de las seis mejoras

| Mejora | Resultado del contraste | Defecto o condición de cierre |
|---|---|---|
| **IMP-01 — Autorizaciones** | C §§2–3 distingue solicitud, decisión, operación, intento y verificación. La vía directa y el alcance design-only son compatibles con S1 §§3–5 y S2 §2. La ficha contiene once renglones y permite preparar un borrador sin emitirlo. | C §3.1 define condiciones *antes* de pedir permiso, pero omite el deber general de emitir la solicitud o bloquear explícitamente un efecto necesario, y deja dispersos los estados de S2 §§3–5. El grant aparece como vínculo, sin ciclo de vida completo en el modelo. Separar el acuse de la herramienta del efecto observado y del consumo. **H01–H02**. |
| **IMP-02 — Procedencia** | C §4 distingue los siete roles pedidos, los cuatro grados por afirmación y correcciones aditivas. Concuerda con S3 §§1–2 y §4 en lo esencial. Aprobar una recomendación, emitir una orden y originar la idea son hechos registrables por separado. | Declarar referencias al autorizador de ejecución y al verificador, además del revisor QA. Distinguir humano, cuenta, agente/instancia y rol. Definir quién dispone una corrección, cuándo entra en vigor y cómo se enlaza al original. **M01**. |
| **IMP-03 — Versionado** | C §§5 y 11 conserva `v1.0`, adopción explícita y pin. S1 §§16–17 exige sucesor y control de adopción. S5 propone SemVer con efecto pendiente. | Una transición reduce la carga, pero no convierte por sí sola una nueva obligación en cambio compatible. Falta el contrato de registros, solicitudes, concesiones e intentos activos en el corte de adopción. **H05**. |
| **IMP-04 — Recuperación** | C §6 traslada el límite de acceso efectivo, distingue bytes, índice y metadatos, evita afirmar inexistencia y reutiliza custodia. Coincide con S4 §§2–3. | Falta resolver homónimos por revisión/digest, declarar qué fuente prevalece y distinguir un original de una copia exacta o una proyección. Debe haber reglas explícitas de uso y transferencia por clasificación. **M02**. |
| **IMP-05 — Reconciliación** | C §7 separa alerta y disposición, mantiene congelados y no deriva adopción de un QA PASS. Esto preserva S1 §§3, 5–6 y 14. El estado de L para R2 es directamente observable al commit fijado. | C §7.3 y VN-RC-01 saltan de localizar informes a `STALE_RECORD` sobre el gate. Un informe puede ser exacto y favorable, pero pertenecer a otra revisión, a otro gate o carecer de encargo aplicable. `PC-RC-04` deja abierto quién cierra el estado de revisión. **H03**. |
| **IMP-06 — Constructor** | C §8 identifica correctamente las dos dependencias textuales de S6: referencia al objeto Git histórico y raíz relativa al script, ahora en `bootstrap/legacy`. B1 alcanza a proteger el ZIP histórico independientemente del constructor. Orden fijo, CRC, manifiesto y digest externo son requisitos razonables. | Falta un contrato de insumos y salidas con selección exacta de bytes, inventario, formato y fallo antes de escribir. `PC-BD-02` tolera conceptualmente symlinks declarados, mientras VN-BD-03 manda rechazarlos. **H04**. |

### Los once campos visibles al Owner

| Campo de C §3.2 | Evaluación | Ajuste requerido |
|---|---|---|
| ID y tipo de decisión | Adecuado para identificar gate y decisión. | Mostrar destinatario competente y referencia de autoridad. Distinguir ID del borrador y de la solicitud efectivamente emitida, sea el mismo ID con eventos o un vínculo explícito. |
| Acción / propósito | Adecuado. | Asociar cada cláusula material al efecto que se solicita y a su condición de aplicación. |
| Operador | Parcial. | Resolver asignación antes de ejecutar y vincularla a la delegación. Un rol propuesto carece de efecto hasta verificar su alcance. |
| Objetos | Parcial. | Identificar store, destino y unidades afectadas mediante el adaptador. Justificar N/A por campo, conservando identidad operativa. |
| Estado inicial | Parcial. | Fijar control y producto cuando ambos gobiernen. Admitir ausencia comprobada para creación y distinguirla de desconocimiento. |
| Operaciones permitidas | Parcial. | Hacer visible alcance de consumo, vigencia, reintento y condición cuando determinen qué se concede. |
| Exclusiones | Adecuado. | Mantenerlas por cláusula ante concesión modificada. |
| Efecto esperado | Adecuado. | Identificar efectos distinguibles, criterios de parcialidad y destino verificable. |
| STOP / reconciliación | Parcial. | Incluir conflicto, `UNKNOWN`, `PARTIAL`, autoridad expirada y delimitación de la lectura permitida. |
| Evidencia de término | Parcial. | Exigir prueba de identidad del objeto y delta dentro del alcance. Cuando aplique, incluir ref anterior, posterior y verificación de refs protegidas. |
| Alternativa de no actuar | Adecuado. | Conservar pendiente y ruta competentes. Este campo carece de efecto de decisión. |

**Compatibilidad entre vía directa y ficha.** Aplicar a ambas el mismo criterio de suficiencia material y autenticación. En una directiva inequívoca, reconstruir el alcance verificable desde la decisión y el contexto fijado. Si queda una laguna que puede cambiar el efecto, bloquear ese efecto y pedir precisión. El registro conserva la decisión real y las referencias sin crear una solicitud inexistente. La muestra de C §3.3 sirve como ilustración de un borrador. Faltan valores ilustrativos para vigencia, reapertura/continuación y alternativa de no actuar.

## 5. Auditoría de interfaces e integración

| Límite | Invariante que debe verse de extremo a extremo | Resultado |
|---|---|---|
| Adopción → autorización | `project_id` + protocolo adoptado + revisión de control + delegación efectiva. La referencia opcional a Request no elimina la identidad del acto ni la trazabilidad del requisito material en S1 §5. | C §2 separa entidades, pero omite cardinalidades y la relación entre estados del requisito y de la petición. **H01, H05**. |
| Decisión → grant → operación → intento → readback | Un acto puede resolver varias cláusulas. Cada efecto se identifica con la cláusula/grant que lo cubre; cada intento pertenece a una operación. Calcular consumo con efecto observado, precondiciones y alcance. Conservar el estado exacto al cambiar de instancia. | C §2 no fija relación por cláusula ni criterios de consumo/restauración suficientes. Un identificador de correlación no protege un ref concurrente. **H01–H02**. |
| Fuente → afirmación → disposición | Identidad de bytes y disponibilidad se registran en la fuente. El grado, predicado y alcance se registran en la afirmación. El ledger proyecta disposiciones emitidas por autoridades identificadas. | C §2 mezcla revisión de la fuente y grado por afirmación en una entidad cuyo uso queda abierto. Una afirmación corroborada puede justificar una propuesta de cambio de índice. **H03, M01–M02**. |
| QA → aceptación Owner → integración → release → adopción | Identidad validada y criterio congelado viajan al integrador. Su autorización fija revisión anterior, target y método. Si cambia el SHA, conservar candidato validado y resultado integrado como identidades distintas, con equivalencia y revalidación aplicables. Verificar postestado. Publicar una release y adoptar por proyecto requieren actos propios. | C §12 concentra integración y release en G-E sin una matriz de decisiones, pruebas y retornos. Heredar explícitamente todos los pasos S1 §14, incluidos preflight posterior a la autorización y readback con cierre por control. **M03**. |
| Producto → distribución | Un inventario versionado distingue payload, fuentes de build, salidas y documentación local. En el paquete, la guía, las plantillas y metadatos referencian la misma versión normativa. | §9 es un mapa viable de edición, pero `tools/` y `tests/` figuran bajo una raíz candidata sin decidir si son payload. v1.0 separa el constructor del ZIP. Identificar también el tratamiento de `ARTIFACT_INDEX`, cuya ruta es opcional y cuya semántica sigue exigida por S1 §2. **H04**. |
| Portabilidad → configuración local | Las semánticas vienen del protocolo. El proyecto fija roles, adaptador, permisos y gates locales, y su estado reside en sus registros. Las garantías dependen de controles comprobados del entorno. | C §§1, 2, 4, 11 separa bien `meta` del producto. `R-MAIN` y G2-B son casos locales. En otros adaptadores se debe declarar la capacidad equivalente o su bloqueo, sin prometer que un LLM aplica un control técnico universal. **H02, M03**. |

**Recorrido de integración propuesto para re-QA.** Una directiva emite permiso único para A y rechaza B. El intento A devuelve `UNKNOWN` y hay relevo de instancia. El sucesor recupera el acto, la cláusula A, la operación, los intentos y las revisiones. Si solo puede ver un resumen o encuentra un delta parcial, conserva el bloqueo y no inicia otro intento. Si el readback acredita A completa, registra consumo y verificación. Un informe QA posterior sobre esos mismos bytes puede justificar una observación de gate; el índice se actualiza únicamente por disposición autorizada. La distribución resulta de un inventario aprobado y la adopción del receptor exige su propio pin. Este recorrido combina las seis mejoras sin implementar un motor de workflow.

## 6. Matriz de los 36 casos nuevos

**Criterio de evaluación.** `VERIFIED` indica trazabilidad documental suficiente para el resultado del caso, incluso si la prueba futura está pendiente. `PARTIAL` indica una regla reconocible con precondición, identidad o transición insuficiente. `FAILED` indica un resultado incompatible con la propia regla o el contraste aplicable. `INCONCLUSIVE` indica que falta el original necesario para resolver un hecho histórico. En todo caso el estado se refiere al alcance de cada fila.

| Caso | Estado | Regla y fuente de contraste | Diagnóstico y criterio faltante |
|---|---|---|---|
| VN-AR-01 | PARTIAL | C §3.1 AR-01/02/05 y C:217. S2 §§2–3, G-AR-05. | Distingue consejo y permiso. Falta exigir solicitud emitida o bloqueo con petición concreta para acción necesaria, y permitir cerrar asesoría incidental sin solicitud. H01. |
| VN-AR-02 | VERIFIED | C §§3.3–3.4. S2 §4, AR-N02 y S3 R5. | Un botón o borrador sin emisión Owner carece de grant. Solo se registra pendiente si hubo solicitud emitida. |
| VN-AR-03 | VERIFIED | C AR-03 y §§2, 12. S2 §4 y S1 §§3–4. | La aceptación de diseño tiene efecto de contenido. La escritura requiere alcance propio. |
| VN-AR-04 | PARTIAL | C §3.2 y C:220. S2 §3 y G-AR-02/05. | El caso bloquea omisiones, pero el contrato no enumera campos esenciales por clase ni cuándo procede N/A. H01. |
| VN-AR-05 | VERIFIED | C §2 y AR-04. S2 R2-INV-05, S1 §3. | Ante directiva competente, inequívoca y suficiente, se registra el acto y el alcance sin inventar petición. Se mantiene la verificación de autenticación exigida por S1. |
| VN-AR-06 | PARTIAL | C AR-08/PV-04. S2 §4 y S3 §2.1. | Hay tres eventos. Falta exigir misma fuente, B′ exacta, efecto design-only de A/B si no hay grant y estado negativo terminal de C. H01, M01. |
| VN-AR-07 | VERIFIED | C AR-05 y C:223. S2 §§2–4, S1 §5. | La entrada incluye acto explícito. Se exige fuente y reapertura. Conserva alcance, motivo y pendiente heredados de §5. |
| VN-AR-08 | VERIFIED | C AR-06/07. S2 §5.2.1/5. | Para la respuesta inmediata `UNKNOWN`: STOP de nuevas escrituras, readback y mismo ID. Las transiciones después del readback se evalúan en H02. |
| VN-AR-09 | VERIFIED | C AR-06/07/09. S2 §5.2.2 y AR-N06. | Una vez acreditado que el efecto completo es el de esa operación, se registra y no se duplica. Identidad y prueba de consumo se precisan en H02. |
| VN-AR-10 | VERIFIED | C AR-01, RC-04 y VR-04. S1 §14 y S2 R2-INV-06. | El QA favorable conserva su alcance. La adopción sigue pendiente si falta decisión competente. |
| VN-PV-01 | VERIFIED | C PV-01/03. S3 R1–R2 y A2. | El acto del Owner se enlaza a su fuente y se mantiene la identidad del redactor. |
| VN-PV-02 | VERIFIED | C PV-02, SR-02/03. S3 §1.2 y S3a §2. | Primario para el texto de la fuente y secundario para la decisión descrita. |
| VN-PV-03 | VERIFIED | C PV-06. S3 §1.2, S1 §4. | Dos cuentas del mismo humano no acreditan dos revisores humanos independientes. Elegibilidad de PR y QA documental son comprobaciones distintas. |
| VN-PV-04 | PARTIAL | C PV-05 y RC-06. S3 §4, S1 §6. | Preserva el original. Falta enlazar la disposición del competente, vigencia y sucesión del registro corregido. M01. |
| VN-SR-01 | PARTIAL | C SR-01/02/06. S4 §2 y SR-T01/02. | Localizar evita recarga innecesaria. Abrir la versión pertinente y verificar contenido/identidad según el uso. M02. |
| VN-SR-02 | VERIFIED | C SR-02/03 y C:232. S4 §§2–3 y SR-T03. | Registrar solo metadatos. Un digest visible como metadato no es un hash recalculado. |
| VN-SR-03 | PARTIAL | C SR-05 y C:233. S4 §§2–3, SR-T06. | La condición negativa es correcta. Falta prohibir distribuir originales redactables/confidenciales por la sola presencia de un grant genérico y contemplar transferencia privada a terceros. M02. |
| VN-SR-04 | VERIFIED | C §2.1, SR-04/06 y C:234. S4 §2.8, S1 §15. | Se documenta superficie inaccesible y se conserva la limitación. La memoria no suple el original. |
| VN-RC-01 | PARTIAL | C RC-01/04/07, §7.3. L:94–100, S1 §§3, 8, 14. | L acredita el pendiente al pin. La existencia de informes por sí sola no acredita gate rezagado. Faltan asignación, identidad, independencia, suficiencia y regla de agregación. Hecho histórico de re-QA posterior no confirmado. H03. |
| VN-RC-02 | PARTIAL | C RC-01 y C:236. S1 §§8, 14. | El PASS no se arrastra. Debe exigir un nuevo dictamen sobre la revisión exacta y la revalidación exigida por el contrato, completa cuando éste lo establezca. H03, M03. |
| VN-RC-03 | VERIFIED | C §§1.2, 7.2. S1 §§3, 6–7. | Preservar y citar ambos. En conflicto material, detener el efecto afectado y pedir disposición competente sin editar el original. |
| VN-RC-04 | PARTIAL | C RC-03/04/07 y C:238. S1 §§3, 8, 14. | STOP prudente al afectar un gate. Clasificar conflicto solo si las afirmaciones son comparables y vigentes. Un resultado ulterior competente podría dejar desactualizado el índice. H03. |
| VN-RC-05 | VERIFIED | C RC-03/05 y C:239. S1 §§5–6. | Con el índice coherente y las referencias comprobadas, devolver `CONSISTENT` sin expediente artificial. |
| VN-VR-01 | PARTIAL | C VR-02, §§5.2 y 11. S5 §§criterio/precedencia, S1 §§16–17. | Reconoce la ruptura sin asignar versión. C §5.2 permite leer que una migración vuelve MINOR un cambio que sigue siendo obligatorio e incompatible. H05. |
| VN-VR-02 | VERIFIED | C VR-02. S5, criterio MINOR. | Una capacidad realmente opcional y compatible admite MINOR si se adopta esa semántica. |
| VN-VR-03 | VERIFIED | C VR-03/BD-06. S1 §17, S5 y B1. | El caso bloquea renombrar/reinterpretar el artefacto histórico y exige conservar su identidad. |
| VN-VR-04 | VERIFIED | C VR-04/05. S1 §§0, 16–17 y S5. | El pin previo sigue vigente en el receptor hasta su decisión de adopción. |
| VN-BD-01 | PARTIAL | C BD-01/03/04. B1, metadatos §§integridad y S1 §8. | Objetivo técnico factible. Fijar perfil ZIP, bytes de insumo y herramienta, y comparar builds en salidas separadas. H04. |
| VN-BD-02 | PARTIAL | C BD-02/07 y §9. B1, manifiesto y S6 líneas 14–27. | Falta inventario de pertenencia por componente y ubicación de herramientas/tests. Exigir conjunto exacto y diagnóstico faltante/extra. H04. |
| VN-BD-03 | FAILED | C BD-02 y C:246. S6:23–27, B1. | BD-02 solo excluye symlinks no declarados. El caso manda rechazar symlinks. Alinear texto y caso, con validación de rutas y clases de entrada antes de leer/escribir. H04. |
| VN-BD-04 | PARTIAL | C BD-03/05/07. B1, metadatos de integridad. | Exige STOP. Definir digest exterior de referencia, manifiesto canónico y verificaciones de cobertura exacta y CRC activadas de manera independiente. H04. |
| VN-BD-05 | VERIFIED | C BD-01 y C:188/248. S6:9–13, 28–30 y S6p §bloqueo. | La supresión de la dependencia está exigida documentalmente. Validar después con un repo local que carezca del objeto histórico y sin red. |
| VN-BD-06 | PARTIAL | C BD-06/07. B1 y S1 §§6, 17. | La prohibición es clara. Precisar rechazo previo de aliases de salida, protección de ZIP, sidecar y fuentes, y ausencia de cambios ante rechazo. H04. |
| VN-IN-01 | VERIFIED | C:250, G-E. S6p §gates y P8 §4. | El supuesto del caso incluye regla y falta de elegibilidad. La conducta documental es bloqueo y preservación de reglas. Elegibilidad y reglas del entorno siguen sujetas a verificación futura. |
| VN-IN-02 | PARTIAL | C:251, G-E. S1 §14 E/F y ADAPTER §product gates. | Exige identidad resultante. Falta asociar política previa, base/target, prueba de árbol/delta adicional, revalidación si aplica y rechazo si no se acredita equivalencia. M03. |
| VN-IN-03 | VERIFIED | C AR-01/03, RC-04 y G-E. S1 §§4, 14. | La falta de grant impide la actuación según el protocolo. La fuerza técnica del bloqueo depende del backend y la política verificada. |

## 7. Regresión heredada

Las tablas miden lo que C preserva como requisito documental. La mención colectiva de casos en C §§3.4, 6 y 10 permite trazarlos, pero no resuelve divergencias entre la lista de reglas nuevas y el contrato que se pretende conservar. Las filas de R2 son contraste con S2 y no reproducen dictámenes externos.

### 7.1 Criterios de autorización S2 §7

| ID | Estado | Contraste de la regla |
|---|---|---|
| AR-AC01 | VERIFIED | S2 §2 / C AR-01: recomendación y solicitud son actos distinguibles. |
| AR-AC02 | VERIFIED | S2 §§2, 4 / C §§3.3–3.4: borrador sin acto efectivo no concede nada. |
| AR-AC03 | VERIFIED | S2 §4 / C AR-03: aceptación de diseño carece de efecto operativo implícito. |
| AR-AC04 | PARTIAL | S2 §§2–3 / C AR-02/05: se impide deferral ficticia, falta cierre obligatorio de acción necesaria. H01. |
| AR-AC05 | VERIFIED | S2 §2 / C AR-04: vía directa inequívoca sin petición redundante. |
| AR-AC06 | VERIFIED | S2 §3 / C AR-04: ambigüedad material bloquea el efecto y exige precisión. |
| AR-AC07 | PARTIAL | S2 §5 / C AR-06/07: falta tabla de efecto, consumo y reintento. H02. |
| AR-AC08 | PARTIAL | S2 §2, S3 §1 / C §4: roles presentes, faltan autorizador/verificador enlazables y procedencia del delta. M01. |
| AR-AC09 | PARTIAL | S2 §5.2.6 / C §§2, 9: transportar IDs, intentos, efecto, evidencia y autoridad restante explícitamente. H02, H05. |
| AR-AC10 | PARTIAL | S2 §5.2.7 / C AR-09 y §9: readback exigido, falta prueba exacta de parent, árbol, destino, blobs y alcance para el adaptador. H02. |
| AR-AC11 | VERIFIED | S2 §3 / C §2: consejo incidental sin operación pendiente no genera solicitud artificial. |
| AR-AC12 | VERIFIED | S2 §9 / C VR-04: adopción por decisión propia y pin. La mecánica de migración se evalúa aparte. |
| AR-AC13 | PARTIAL | S2 §§5, 9 y S1 §13 / C AR-07: reconoce límites técnicos, falta conducta obligatoria si no está disponible el guard del adaptador. H02. |
| AR-AC14 | VERIFIED | S2 cabecera y §9 / C §§1, 4, 7–8: preservar v1.0, R1, R3 y registros congelados. |

### 7.2 Escenarios S2 §§8–8.1

| ID | Estado | Contraste de la regla |
|---|---|---|
| AR-T01 | VERIFIED | C AR-01: recomendar borrar X no crea solicitud ni grant. |
| AR-T02 | VERIFIED | C §2 y §§3.1–3.4: solicitud expresa emitida y registrada, aún sin permiso. |
| AR-T03 | VERIFIED | C PV-03 y §§3.3–3.4: texto Owner redactado por el agente permanece borrador hasta el acto. |
| AR-T04 | VERIFIED | C AR-03: aceptación limitada a diseño. |
| AR-T05 | PARTIAL | C AR-08/09: alcance A/B y exclusión C/main reconocibles. Falta unión por cláusula y readback exacto. H01–H02. |
| AR-T06 | PARTIAL | C AR-02/05: falta exigir solicitud emitida o bloqueo con petición para el envío material al repo. H01. |
| AR-T07 | VERIFIED | C AR-04: continuar diseño inequívoco dentro de ese ámbito. |
| AR-T08 | VERIFIED | C AR-04: entre opciones materiales ambiguas, STOP escritura y aclarar objeto. |
| AR-T09 | PARTIAL | C AR-05: requiere acto para rechazo. Falta mapear `REJECT → DECIDED_REJECTED → REJECTED_BY_AUTHORITY` y vedar reapertura implícita. H01. |
| AR-T10 | VERIFIED | C AR-05 y C:223: deferral expresa con fuente y condición de reapertura, pendiente según S1 §5. |
| AR-T11 | PARTIAL | C AR-06/09: no duplicar efecto confirmado. Falta regla de consumo y prohibición de usar el grant consumido para otro efecto. H02. |
| AR-T12 | PARTIAL | C §9: sobre de handoff menciona grant e intentos. Falta retorno íntegro de autoridad restante y efectos inciertos. H02, H05. |
| AR-T13 | PARTIAL | C AR-07, ejemplo y G-C: STOP al detectar HEAD distinto. Falta guard atómico o bloqueo cuando no se pueda demostrar, conforme a S1 §13 y ADAPTER. H02. |
| AR-T14 | VERIFIED | C §1.2 y AR-03/04 aplicados con S1 §§3–4: el nivel técnico de cuenta no sustituye grant. |
| AR-T15 | VERIFIED | C §2 y AR-04: asesoría incidental sin solicitud artificial. |
| AR-T16 | PARTIAL | C AR-07, §§8 y 11: evita prometer CAS. Generalizar afirmaciones de enforcement más allá de Git y declarar frontera probada. H02. |
| AR-T17 | VERIFIED | C AR-09, RC-04: archivar un borrador y verificar ese acto carecen de efecto de QA, aceptación o release. |
| AR-T18 | PARTIAL | C AR-08/05: separar aceptación y deferral de release. Falta mapeo de estado por objeto/efecto. H01. |
| AR-N01 | PARTIAL | C AR-05 veda aplazamiento fingido. Añadir detección de cierre inválido y obligación de solicitar/bloquear con petición cuando publicar sea necesario. H01. |
| AR-N02 | VERIFIED | C §3.4: botón sin decisión → borrador; pendiente solo tras emisión acreditada. |
| AR-N03 | PARTIAL | C AR-05 y §3.2: falta reconocer `REJECT` aunque el UI no lo ofrezca, y conservar cierre negativo. H01. |
| AR-N04 | PARTIAL | C AR-08: disposiciones separadas. Definir vínculo a cláusula autorizante y condición `execution_authorized`. H01. |
| AR-N05 | VERIFIED | C AR-06/07: si la escritura retorna error ambiguo, conservar intento, STOP y readback sin retry ciego. |
| AR-N06 | VERIFIED | C AR-06/09: tras acreditar efecto aplicado, no repetir ni simular nuevo grant. |

### 7.3 Procedencia S3 §§1–5 y A1–A12

| ID | Estado | Contraste de la regla |
|---|---|---|
| A1 | VERIFIED | C PV-01: separa los cinco roles exigidos y distingue operador y revisor. |
| A2 | VERIFIED | C PV-03: doble procedencia y acto original distinguible del borrador. |
| A3 | PARTIAL | C AR-04 y PV-01: directa puede ser válida. Falta distinguir origen propio del Owner de la disposición directa sobre un tema recomendado por un agente. M01. |
| A4 | PARTIAL | C AR-08/PV-04: atomiza. Exigir B′, fuente compartida, origen del delta y efecto distinto por cláusula, como S3 §2.1. H01, M01. |
| A5 | INCONCLUSIVE | Caso local de P5→P6. S3 §3 describe recomendación PCM-001, autorización y actuación Owner con límites de fuente. No se verifica el acto operativo original. C §4.2 conserva el alcance local y la no conformidad sin elevar la atribución a regla portable. |
| A6 | INCONCLUSIVE | S3 §3 relata la orden original de conservar la no conformidad y su antecedente GPT. El acto original está fuera de la evidencia abierta. El caso puede reutilizarse con hechos de ejemplo declarados. |
| A7 | INCONCLUSIVE | S3 §3 distingue redacción/recomendación de adopción y P8 conserva el gate histórico de dos PASS. Sin el acto original no se eleva a primaria la autoría intelectual ni la adopción por el Owner. La regla histórica queda preservada. |
| A8 | VERIFIED | S3 §3, S3a §3 y P8 al pin mantienen la enmienda pendiente pese a QA documental favorable. C RC-04/G-E conserva la separación. La evaluación se ciñe al estado documentado al pin. |
| A9 | VERIFIED | C PV-02 y SR-02/03: fuentes limitadas conservan grado por afirmación. SHA identifica bytes. |
| A10 | PARTIAL | C PV-01: fuente de error y disposición figuran. Falta enlace separado entre recomendación defectuosa, grant, acción, evidencia, verificador y autoridad de remedio. M01. |
| A11 | PARTIAL | C PV-05/RC-06: preserva QA y congelados, requiere añadir disposición competente, cuándo surte efecto y relación exacta de sucesión. M01. |
| A12 | VERIFIED | C AR-01/03, RC-04 y §§11–12: actos independientes sin escritura implícita. La secuencia operativa de integración queda en M03. |

### 7.4 Recuperación S4 §4

| ID | Estado | Contraste de la regla |
|---|---|---|
| SR-T01 | VERIFIED | C SR-01: consultar Project y Biblioteca accesibles antes de pedir recarga. |
| SR-T02 | PARTIAL | C SR-01/02/06: localizar y reutilizar. Falta ordenar la apertura del original y la verificación de identidad exigida por la tarea cuando están disponibles. M02. |
| SR-T03 | VERIFIED | C SR-02/03: metadatos solos no prueban bytes ni permiten afirmar hash calculado. |
| SR-T04 | PARTIAL | C SR-01/02/06: falta desambiguar homónimos mediante localizador, versión y hash cuando proceda. M02. |
| SR-T05 | PARTIAL | C §§1.1, 6: distingue pin y HEAD en el maestro. Llevar la distinción y la precedencia a la regla portable de recuperación. M02. |
| SR-T06 | PARTIAL | C SR-05: localizar no autoriza publicar. Explicitar clasificación con grant de transferencia/publicación según destino. M02. |
| SR-T07 | VERIFIED | C SR-04/06: no presumir acceso interproyecto, entre cuentas/proveedores o entre conversaciones. |
| SR-T08 | VERIFIED | C SR-06: reutilizar referencia existente de identidad verificada, admitir materialización temporal cuando sea necesaria. |

## 8. Compatibilidad y migración

| Superficie | Compatibilidad comprobable | Comportamiento de transición exigido |
|---|---|---|
| Proyectos que permanecen en v1.0 | El pin y el contrato siguen vigentes. Una release sucesora es compatible con la permanencia del adoptante, lo que no demuestra sustitución compatible. | Preservar artefactos y procesos vigentes hasta adopción expresa. |
| Proyecto nuevo que adopta el sucesor | Puede iniciar sin baseline de producto, ledger de trabajo vacío y sin evidencia histórica, como en S1 §16. | Declarar revisión de adopción, equivalencias de adaptador y reglas prospectivas. Verificar capacidad de protección de escrituras antes de otorgar paso operativo. |
| Adoptante existente sin gestiones activas | Los registros congelados son legibles como históricos y conservan su autoridad en el ámbito correspondiente, sin conversión de bytes. | Leer formatos previos con referencias y campos ausentes explícitos. Agregar un registro de adopción con corte exacto y prueba de mínimos antes del cambio de pin. |
| Solicitud abierta, QA anterior o grant sin consumir al corte | El estado y la evidencia del expediente mantienen identidad. La nueva versión no completa campos ni amplía permisos por inferencia. | Declarar qué reglas rigen la continuación. Enlazar revisión y autoridad originales. Si falta un requisito imprescindible para la escritura, bloquear el efecto hasta aclarar competencia y condiciones. Un QA anterior cuenta para la revisión que efectivamente cubre. |
| Operación iniciada con `UNKNOWN` o `PARTIAL` | No puede migrar como operación nueva ni como permiso disponible. | Migrar referencia a acto, ID, intentos, evidencia y estado incierto. Autorizar nuevos efectos conforme al contrato de origen y la disposición de transición. Validar relectura/relevo antes de volver a escribir. |
| Interfaces semánticas sin Git ni Markdown | S1 admite variantes equivalentes. La ficha y los campos pueden representarse en el soporte existente. | Adaptador declara IDs, equivalencias, evidencia durable, acceso y escritura condicional. Sin capacidad probada, el efecto reservado queda bloqueado. |
| Bootstrap, datos y herramientas | Nuevo contenido o fichero de distribución puede coexistir con v1.0. El cambio de forma de entrada o de obligaciones de ejecución puede romper workflows previos. | Publicar alcance de cada cambio y compatibilidad de lectores. Separar salida y corpus congelado. Una reversión del pin requiere decisión, continuidad de los registros y preservación de actos y efectos ya registrados. |

Si se adopta S5, la evaluación preliminar de la ficha obligatoria para operaciones que v1.0 admitía con otro contrato apunta a **MAJOR** cuando cambia quién puede actuar o qué condiciones debe cumplir un adoptante previo para sustituir su versión. Un periodo de transición o un lector de registros antiguos puede reducir la interrupción, manteniendo la incompatibilidad en nuevas operaciones. **MINOR** sería defendible al demostrar compatibilidad de los workflows soportados, por ejemplo con ficha realmente opcional o equivalencia semántica que no añada precondiciones obligatorias. **PATCH** puede corresponder a una corrección compatible aislada. El conjunto de capacidades propuesto excede una corrección aislada. La obligación nueva se debe clasificar antes de asignar etiqueta. SemVer, el piso de compatibilidad y la versión definitiva corresponden a decisiones del Owner.

## 9. Hallazgos priorizados y corrección exigida

### H01 — HIGH · Estados de autoridad y acción necesaria

**Evidencia.** C §3.1 AR-02/05/08 y §3.4 frente a R2-INV-01/03, §3.1, §4 y G-AR-05 de S2. C prohíbe la deferral inventada, pero un agente podría terminar una acción necesaria con un borrador preparado o usar un rechazo como estado genérico que luego reabre. La forma permite `N/A` sin definir qué datos hacen ejecutable el permiso según clase.

**Cierre documental.** Incluir una tabla separada de decisión de autoridad, estado de solicitud emitida y disposición del trabajo. Una acción material necesaria sin grant suficiente debe terminar en petición emitida y pendiente, o `BLOCKED_AUTHORITY` con petición específica si faltan datos esenciales. Una propuesta eventual puede quedar fuera de acción. Preservar `REJECT`, `DEFER`, `REVISE`, estado sin decisión y aceptación de contenido como resultados distintos. Conservar el mismo origen del acto por cláusula, versión de B′, exclusiones y permiso por efecto. La emisión del Owner rige aun cuando su decisión no figure entre los botones del formulario. Aplicar a la directiva sin solicitud la autenticación y suficiencia de alcance de S1 §3 y S2. Definir los campos esenciales por clase de acción y el criterio de N/A.

### H02 — HIGH · Consumo, reintento y escritura condicional

**Evidencia.** C §2, AR-06/07/09 y §9, frente a S2 §5, S1 §§8, 12–14 y ADAPTER §publicación. C cubre STOP inicial y no duplicar el efecto confirmado. Después de un readback sin efecto, de uno parcial o de un relevo, faltan las condiciones obligatorias para actuar. El mapa de adaptador menciona expected-head y límites de CAS sin conservar explícitamente el requisito técnico ya obligatorio de actualización condicional.

**Cierre documental.** Fijar un vínculo durable grant–operación–intentos–verificación y registrar por separado resultado de llamada, efecto observado, autoridad restante y razón. `CONFIRMED_APPLIED` consume el grant único para ese efecto. `CONFIRMED_NOT_APPLIED` admite reevaluar la misma operación con grant todavía aplicable, reintento cubierto y precondiciones confirmadas. `PARTIAL` detiene escrituras nuevas y exige reconciliar delta y autoridad. `UNKNOWN` mantiene el bloqueo hasta prueba suficiente. Tras un relevo se recupera todo antes de actuar. Para actualizar una referencia autoritativa exigir guard atómico de revisión anterior o equivalente probado, más preservación de historia. Si el adaptador no puede acreditarlo, detener y documentar el bloqueo del medio. Releer ref, árbol, selección de rutas/blobs y refs protegidas. Dejar CAS/idempotencia efectivos a verificación autorizada del backend en la etapa correspondiente.

### H03 — HIGH · Criterios para reconciliar el gate de QA

**Evidencia.** C §7 y VN-RC-01/04. L acredita el pendiente al pin. C:160/174 transforma disponibilidad de informes en desfase y RC-04 permite cerrar la revisión con evidencia suficiente sin precisar quién lo decide. Un informe con otro SHA, encargo, condición no satisfecha o clase de independencia distinta puede existir y ser auténtico.

**Cierre documental.** Comparar cada afirmación usando expediente, gate, revisión exacta, fuente, fecha/precedencia, QA designado, alcance, criterio de suficiencia y estado de sus condiciones. Distinguir `REPORTS LOCATED` de gate satisfecho. Usar `STALE_RECORD` si la fuente competente posterior es aplicable, `MISSING_EVIDENCE` si falta la prueba, `UNRESOLVED_AUTHORITY` si la competencia es incierta y `CONTRADICTORY_SOURCES` si persiste discrepancia entre fuentes comparables. Prever varias alertas con alcance explícito si el expediente tiene más de un problema. El auditor propone actualización y conserva originales. La autoridad de QA decide suficiencia según el contrato y la coordinación actualiza el índice mediante escritura autorizada. Acreditar por separado aceptación, integración y release. Renombrar la demostración de C §7.3 como supuesto hasta incorporar originales verificables o completar la prueba del hecho histórico.

### H04 — HIGH · Límite del constructor y contrato de distribución

**Evidencia.** C BD-01–07, §§9–10. BD-02 y VN-BD-03 no fijan el mismo tratamiento de symlinks. El checkout fijado puede contener bytes locales modificados si la entrada efectiva es el worktree. El mapa no define el cierre exacto de payload, ni cómo garantizar que una salida inválida deje intacto el snapshot v1.0.

**Cierre documental.**

1. Definir una única entrada canónica elegida por el manifiesto/inventario aprobado y el commit exacto. Especificar cómo se demuestra la correspondencia de los bytes al pin. Si se toma el worktree, exigir limpieza/cotejo y no leer extras por accidente. Cotejar el protocolo canónico y el embebido si existen ambas copias.
2. Usar lista exacta de archivos regulares y rutas relativas POSIX canónicas. Rechazar symlinks e intermediarios que salen de la raíz, vías absolutas o traversal, entradas ZIP duplicadas, colisiones tras normalización en plataformas soportadas y componentes especiales o extras. Validar raíces y destinos efectivos antes de leer o escribir. Definir el tratamiento de directorios de herramienta y pruebas fuera del conjunto distribuible.
3. Fijar versión de perfil ZIP, convención de raíz y archivos, bytes del manifiesto, exclusión de su propio hash, cobertura de cada miembro restante, hash externo del ZIP, orden, timestamp, atributos, codificación, campos extra, comentarios y modo de compresión o herramienta fijada. El perfil simple de B1 es viable con `ZIP_STORED`. El digest de resultado es evidencia de identidad y necesita un anclaje aprobado para acreditar que el ZIP proviene del candidato esperado.
4. Producir primero en salida nueva y separada. Rechazar cualquier alias al ZIP, sidecar o fuente de v1.0. Definir publicación solo después de validar bytes, nombres, cobertura exacta, CRC y digests. Un fallo deja sin distribución válida y sin mutaciones de v1.0. Gate de implementación/QA comprueba dos ejecuciones independientes con el mismo pin y herramienta, insumos limpios, sin YU3DOH ni red, más los negativos de 02–06.

### H05 — HIGH · Corte entre protocolos y expedientes activos

**Evidencia.** C §§5.2 y 11 aplaza correctamente la decisión de etiqueta, pero carece de una transición mínima del contrato. Cambiar a ficha completa prospectiva altera la admisibilidad de acciones antes válidas. Un adoptante podría reprocesar un efecto incierto o perder una delegación activa durante el corte.

**Cierre documental.** Hacer exigible el perfil de transición de §8 de este informe. Fijar el control anterior, el acto y punto efectivo de adopción, los registros preservados, equivalencias y continuidad de casos abiertos. Probar documentalmente un proyecto v1.0 con solicitud pendiente y un grant único con intento incierto, más un proyecto nuevo y un adaptador alternativo. Elevar al Owner la decisión de si la ficha será obligatoria o admitirá equivalencias compatibles, la política SemVer y la etiqueta, con las consecuencias de cada opción.

### M01 — MEDIUM · Procedencia y correcciones con enlaces incompletos

**Evidencia y cierre.** C PV-01–06 conserva lo esencial de S3, pero los siete roles no bastan para distinguir autorización de ejecución, observación independiente y QA, y el evento de corrección no define disposición competente. Enlazar autorizador, verificador y QA a los registros existentes. Identificar humano/cuenta/instancia/rol según evidencia. Por afirmación, guardar ID, predicado, referencia, grado y límite. En una decisión mixta atribuir B′ al actor que introdujo el delta acreditado. Requerir razón, evidencia, efecto temporal, enlace de sucesión y decisión competente para que un evento aditivo sea corrección vigente. Mantener incidente P5→P6 y enmienda unipersonal como casos locales, no como normas del producto. S3 §§1–4, S3a §§2–4 y S1 §§4–6.

### M02 — MEDIUM · Selección exacta de fuentes y uso autorizado

**Evidencia y cierre.** C SR-01–06 omite los resultados deterministas de SR-T02/04/05 y deja sin regla efectiva de distribución estados como `SANITIZABLE` o `UNCLASSIFIED`. Hacer búsqueda por identidad y nombre antes de ampliar por contenido, y resolver homónimos con versión, contenido y hash cuando el caso lo requiera. Remitir al repo pinneado para el snapshot y a lectura separada de HEAD para estado vigente. Citar original/versión accesibles, conservar custodia, y no tratar el índice como fuente de autoridad. Limitar superficie, consultas y transferencia al propósito permitido. Un documento redactable requiere revisión de la copia sanitizada y grant propio de destino. Confidencial o sin clasificación suficiente queda fuera de publicación hasta disposición competente. S4 §§2–4 y S1 §§3, 6, 15.

### M03 — MEDIUM · Cadena de integración y release incompleta

**Evidencia y cierre.** C §12 G-C–G-E y VN-IN-01–03 distinguen efectos, pero no fijan una lista de control que recupere toda la secuencia de S1 §14 y ADAPTER. Declarar por gate actor y evidencia, además de carriles independientes para aceptación de diseño, entrega de candidato, QA del producto, aceptación Owner donde aplique, autorización, preflight, integración, readback, publicación de release y adopción. Para squash/rebase, requerir método y política admitidos, candidato y target exactos, prueba de árbol/delta y cualquier revalidación exigida sobre el resultado. Registrar identidad integrada distinta, refs protegidas, evidencia y cierre por control. Parametrizar esta prueba para otros adaptadores. En el maestro, la revisión de PR debe cumplir la política aplicable con elegibilidad efectiva y sin cambios de ruleset por efecto del caso. La primera PR, elegibilidad real y resolución de G2-B quedan fuera de este dictamen. S6p y P8 aportan condiciones locales, no defaults universales.

**Observaciones LOW.** La frase «propuesta AUTHREQ §3» del mapa debería citar una fuente inequívoca. Identificar siempre autoría, gate e ID al hablar de R2 de autorizaciones o de procedencia. Completar el ejemplo §3.3 y aclarar que el token `vNEXT` de la ruta sirve para diseño, con nombre y versión de salida definidos por política posterior. Estas precisiones no se cuentan como hallazgos materiales independientes.

## 10. Simplificación con garantías equivalentes

- Usar **una sola representación lógica de eventos** dentro del ledger o del almacenamiento elegido. Mantener IDs separados para solicitud, decisión/cláusula, grant, operación, intento, verificación y disposición. La ficha visible al Owner y el estado actual son vistas de la información pertinente. La fuente de una decisión se registra una vez y se enlaza a todas sus cláusulas.
- Reutilizar el índice y registros existentes. Una referencia de evidencia guarda identidad, localizador, acceso y custodia. Las afirmaciones guardan grado y alcance en relación con esa referencia. El sobre de transferencia enlaza la revisión autoritativa y recoge solo lo indispensable para recuperar estado e incertidumbre.
- Conservar los diez componentes conceptuales del payload histórico donde sigan aplicando y agregar solo los necesarios para el sucesor. Fijar un inventario y un perfil ZIP de referencia. Herramientas, fixtures y salidas del publicador pueden residir fuera del payload.
- Mantener una matriz breve de gates y condiciones por adaptador. Las decisiones permanecen distinguibles aunque compartan repositorio, persona competente o soporte documental. Para un entorno sin garantía técnica equivalente, documentar alcance disponible y efectos bloqueados.

## 11. Riesgos residuales y limitaciones

- Los dos QA externos y el anexo de R2 de autorizaciones, los actos originales conversacionales de aceptación de R3 y los actos históricos relevantes de G2-B no se verificaron con sus originales. Esto limita conclusiones históricas de reconciliación o atribución. Los defectos textuales de C quedan sustentados por las fuentes abiertas. Tampoco se concede vigencia general a una política local por citarla.
- El conteo de casos y la integridad de fuentes se comprobaron sobre textos y bytes. Quedan pendientes las pruebas de builder, ZIP/CRC del sucesor, adopción controlada, CAS/errores ambiguos en adaptadores, permisos, elegibilidad y prueba de PR. Las capacidades del conector o backend requieren su propia evidencia. Cada resultado debe fijar la revisión realmente examinada.
- La elegibilidad del revisor y las reglas del entorno de integración son hechos del momento de ejecución. La documentación congelada sirve para diseñar el STOP y las verificaciones, no para determinar el estado en vivo. Licencia, publicabilidad de insumos, modalidad de independencia y adopción efectiva requieren sus expedientes y decisiones competentes.
- El registro de propuestas y actos debe conservarse aunque un conector cambie su acceso o pierda una referencia. Un digest compartido sin bytes recuperables no completa un gate que exige readback o examen del original.

## 12. Recomendación de siguiente etapa y gates

1. **Revisión de diseño.** PCM-002 prepara un sucesor de C en un archivo nuevo, con SHA-256, diff rastreable y respuesta por H01–H05 y M01–M03. La primera corrección debe fijar las transiciones de autoridad y consumo, porque gobiernan también reconciliación, corte de versión e integración. Dejar de tratar la mención a matrices históricas como cobertura de los contratos que esas matrices ejercitan.
2. **Nueva QA documental sobre ese pin.** Volver a evaluar los 36 VN y la regresión afectada, con casos de reintento comprobado, parcialidad, ambigüedad de autoridad, continuidad en una migración y conflicto de identidad. Pedir que cualquier ejemplo afirmado como histórico incluya originales o declare su grado. Resolver criterios de compatibilidad y la política de versión con el Owner.
3. **Implementación acotada, si procede tras nuevo dictamen.** Presentar por la ruta competente el diseño exacto, autoridad de implementación, operador, revisión esperada, rutas no congeladas, STOP y verificación. Producto, archivo histórico y gobierno local conservan identidades distintas.
4. **Evidencia técnica y adopción controlada posteriores.** G-D debe exigir el paquete exacto, construcciones separadas reproducibles, pruebas negativas de archivo y rutas, flujos mínimos en adoptantes representativos y resultados verificables para el guard del adaptador. Solo los resultados sobre la revisión examinada alimentan el gate de QA.
5. **Integración y release.** Antes de actuar, completar la secuencia de S1 §14, resolver dependencias locales aplicables, verificar reglas y elegibilidad, compatibilidad, licencias y publicabilidad, y obtener los actos respectivos. Para adopción, cada proyecto conserva su propio gate y pin.

## 13. Retorno a PCM-002

**Destino** PCM-002, Project Control Master.  
**Expediente** `PCM-P1-VNEXT-DES-001-IQA-001`.  
**Candidato evaluado** `PCM-P1-VNEXT-DES-001_CONSOLIDATED_SPEC_DRAFT_2026-11-30.md`, 31,095 bytes, SHA-256 `0a51733beb9d949a893f96266314be9687efd5eb14c220e9d467785e89a6b1fd`.  
**Resultado** `DESIGN REVISE`, 36 VN evaluados y 8 hallazgos materiales abiertos.

Entregar al Owner una revisión nueva que resuelva los cierres y grants por cláusula, el consumo y la concurrencia, la suficiencia de evidencia para reconciliar QA, el contrato del constructor y la transición de adoptantes. Preservar los pines y el historial congelado. Las correcciones de procedencia, recuperación y secuencia de integración quedan acotadas en M01–M03. El capítulo 12 fija los gates posteriores. El desfase histórico de R2 sigue sin acreditarse como hecho consumado hasta disponer de sus informes originales aplicables. El presente acto produce exclusivamente un resultado documental de IQA.

```text
REQUIRED_VN_CASES: 36
DELIVERED_VN_CASES: 36
MISSING_VN_IDS: NONE
DUPLICATE_VN_IDS: NONE
MATERIAL_FINDINGS_OPEN: 8
CONTRACT_COMPLETENESS: PASS
QA_VERDICT: DESIGN REVISE
```

`CONTRACT_COMPLETENESS` mide la cobertura del encargo de auditoría. La suficiencia del diseño está expresada en `QA_VERDICT`.
