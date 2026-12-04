# Project Control Master — Dictamen independiente focalizado de vNEXT R6

**Encargo** `PCM-P1-VNEXT-DES-006-IQA-006`  
**Fecha** 3 de diciembre de 2026  
**Candidato** `PCM-P1-VNEXT-DES-006 / R6`, 102,450 bytes, SHA-256 `83279aeaf2240863758d65bc6e88bd3010e416cb2199074427942ec4a6983506`  
**Autoridad** Despacho directo del Owner en esta conversación, `GRANTED`, para `STRICT READ-ONLY / FOCUSED INDEPENDENT DESIGN QA / REPORT ONLY`.  
**Evaluador y retorno** Instancia ChatGPT revisora de IQA-005, ajena a la preparación de R6, con acceso a los adjuntos binarios y a los blobs públicos que se indican en §2. La independencia humana y elegibilidad de PR quedan fuera de lo acreditado. Retorno a PCM-002 / Project Control Master.

## 1. Dictamen

**`DESIGN REVISE` para R6.** Se identificaron **tres hallazgos materiales**: IM-07 exige ausencia del ID para una operación que puede necesitar completar una reserva existente, IM-01/03/05 dejan indeterminado el control del estado del destino antes de enviar un encargo, y `VN-IM-03` admite exigir un grant nuevo incluso cuando el encargo B ya está expresamente cubierto por un grant reutilizable vigente.

El diseño separa bien rol, instancia, encargo, actor, conversación, revisión y permiso. Los riesgos comprobados están en las transiciones y sus condiciones de ejecución. El hash de R5 y su dictamen se verificaron. El `DESIGN PASS` de IQA-005 sigue referido a R5. La incorporación de IMP-07, la aceptación de un sucesor y sus autorizaciones operativas requieren decisiones propias.

## 2. Identidad y evidencia

### 2.1 Paquete y bytes

Los seis miembros cubiertos por el manifiesto coincidieron con sus hashes. Se comprobó CRC del ZIP de transferencia. R5 e IQA-005 coincidieron byte por byte con las copias examinadas o entregadas durante IQA-005. En memoria se reconstruyó R6 a partir de una copia de R5 y el diff adjunto y se confirmó igualdad de todos los bytes con R6. Las fuentes y los documentos examinados se preservaron.

| Clave | Archivo | Bytes | SHA-256 calculado |
|---|---|---:|---|
| R6 | `PCM-P1-VNEXT-DES-006_R6_PROPOSED_IMP07_INTEGRATED_SPEC_2026-12-03.md` | 102,450 | `83279aeaf2240863758d65bc6e88bd3010e416cb2199074427942ec4a6983506` |
| R5 | `PCM-P1-VNEXT-DES-005_R5_FOCUSED_CLOSURE_CORRECTIVE_SPEC_DRAFT_2026-12-02.md` | 80,424 | `25e0618857fb42d71a1c74157c9b977d55954feab944c6d9bb409b667ada47ea` |
| IMP | `PCM-IMP-07-DES-001_DYNAMIC_SPECIALIZED_INSTANCE_MANAGEMENT_2026-12-02.md` | 31,038 | `4c03181b6c91819aa6903798a546a87f874dc32f2c859938878edf8a2a2abacf` |
| Q5 | `PCM-P1-VNEXT-DES-005_IQA-005_INDEPENDENT_REPORT.md` | 17,917 | `e8fd0ab052165caa165831f7712b79f76109b6dce43bcbd70a089a665a157544` |
| D | `PCM-P1-VNEXT-DES-006_IQA-006_PREPARED_READ_ONLY_ASSIGNMENT.md` | 4,078 | `279845c51513a5e86a0c84b7d75546760c8baf065e4a155a568d4a3460ff2fc4` |
| Delta | `PCM-P1-VNEXT-DES-006_R6_VS_R5.patch` | 37,026 | `1de4b304fc92758e69d4311f71122e37fce910d072b9f2613d956f5df4a874dd` |
| M | `PCM-P1-VNEXT-DES-006_IQA-006_PREPARED_TRANSFER_MANIFEST.sha256` | 763 | `612997818ac4177c25a4767f8debb7d1e7b572f7096325ed99851af6c1633b8c` |
| ZIP | `PCM-P1-VNEXT-DES-006_IQA-006_PREPARED_TRANSFER.zip` | 103,513 | `9a3ae6d78a6beb0cd6322e4da5853474c637c275d85023df13313f81917585db` |

### 2.2 Fuentes por pin y autoridad

`DEV` = `e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6` y `META` = `c5f23b9b1533e616a1593d2b74ae35beb696f026` en `KhaosMagnus/Project-Control`. `MO` = `2477f1d819eedfafa5512e72948e3f9df5818011` en `KhaosMagnus/Bot-MO-SHI`. En las fuentes accesibles se recalculó el Git blob SHA-1 de los bytes recuperados por el commit y la ruta exactos. Los números de línea del informe remiten a las versiones identificadas.

| Fuente | Pin | Git blob SHA-1 | Verificación y límite |
|---|---|---|---|
| S1 · Protocolo v1.0 | DEV | `1ac3689c1e811d1594291afee6b2c1c6efd093d0` | Verificado. Contrato congelado, en especial §§2–4, 7, 12–13, 15–17. [Protocolo v1.0](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/protocol/GENERIC_PROJECT_CONTROL_PROTOCOL-v1.0.md) |
| IR · Registro de instancias | DEV | `8a7a5d5231d9ac53aaeb2f40993e2f0040a18027` | Verificado. La plantilla ya prevé identidad, rol, actor y recuperación, IR:4–17. [INSTANCE_REGISTRY.md](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/templates/INSTANCE_REGISTRY.md) |
| TE · Sobre de transferencia | DEV | `b46aa8896d50db18d6c96177b8285fcf048f71a0` | Verificado. Prevé fuente y destino por rol/instancia y acuse antes de acción material, TE:4–5,19. [TRANSFER_ENVELOPE.md](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/templates/TRANSFER_ENVELOPE.md) |
| RR · Registro de roles | DEV | `81002c375212530db94be5eb4faf61f2da9c793b` | Verificado. Prevé asignación antes de uso y competencias separadas, RR:7–24. [ROLE_REGISTRY.md](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/templates/ROLE_REGISTRY.md) |
| SH · Guía de arranque | DEV | `96c3f6d5403ff7857f94c32b8fa4ceb5499edd31` | Verificada. Configuración de coordinador, registro, guard y readback de bootstrap, SH:15–25,36–46. [START_HERE.md](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/START_HERE.md) |
| AD · Adaptador GitHub v1.0 | DEV | `e2e563106a29ff3ae63a71009ad20035de906b09` | Verificado. Guarda efectiva y readback, AD:13–18. [Adaptador GitHub](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/adapters/GITHUB_DEFAULT.md) |
| S2 · Diseño de autorizaciones R2 | META | `3e817012a1207eec3fe20a058333724b13b20506` | Verificado. Fuente de 38 controles, y contraste de autoridad, grant y reintento. [Diseño de autorizaciones](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/planning/PCM-GOV-AUTHREQ-DES-002_R2_AUTHORIZATION_GATE_CORRECTIVE_CANDIDATE_2026-11-22.md) |
| S3 · Procedencia local | META | `9ed659715a47a199df4b21005382c68678958dc8` | Verificado. Doce casos de procedencia, con grados por afirmación. [Contrato de procedencia](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/records/provenance/PCM-GOV-PROV-DES-003_ATTRIBUTION_CONTRACT_R3_CORRECTIVE_DRAFT_2026-11-20.md) |
| S4 · Recuperación documental | META | `3b83f096e4d5f2f534db116239fae6bdc76902b2` | Verificada. Custodia, acceso, copia y ocho casos documentales. [Guía local](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/planning/PCM-GOV-RECOVERY-SOURCE-001_PROJECT_LIBRARY_DISCOVERY_CONTROL_2026-11-22.md) |
| S5 · Versionado | META | `c03dee5fad56a09113741b0cda33065fff374221` | Verificado. Propuesta SemVer con adopción pendiente. [Propuesta](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/proposals/PCM-VERSIONING-001_SEMVER_POLICY_PROPOSAL_2026-11-22.md) |
| MO-I · Registro Bot MO-SHI | MO | `b8e714f8e9aecdcb365b1e458f0ed36a790bdb33` esperado | **INCONCLUSIVE** para el contenido directo. Ruta `INSTANCE_REGISTRY.md` y blob declarados por IMP:39. GitHub devolvió 404 por la ruta fijada y el navegador mostró la misma respuesta. |
| MO-S · Estado Bot MO-SHI | MO | `b5fbfc9afffea935d07ef1d432cb68793fbafeb4` esperado | **INCONCLUSIVE** para el contenido directo. Ruta `PROJECT_STATE.md` y blob declarados por IMP:40. GitHub devolvió 404 por la ruta fijada. |

**Hechos observados:** despacho de IQA-006, integridad de la transferencia, contenido y alcance del PASS IQA-005, textos exactos de R5/R6/IMP y de los blobs públicos accesibles. Las lecturas de repositorio fueron de solo lectura. Este informe no se apoya en builds, pruebas de producto, inspecciones de HEAD mutable para historia, ni modificaciones en GitHub.

**Afirmaciones de fuente:** R6:7–9,416–419,461–463, e IMP:7–11 registran la aceptación G-C de R5 y la autorización de preparación documental de IMP-07. Los actos originales de esas dos decisiones no viajaron en el ZIP. Se mantienen como antecedentes reportados, con el alcance que esas fuentes declaran. Q5 prueba su dictamen de R5, no el acto posterior de aceptación. IMP:39–42 afirma el uso local de un locator de encargo y el pin v1.0 de MO-SHI. Las dos rutas fijadas no fueron accesibles ni se obtuvo un export binario verificable. Un 404 no determina existencia, visibilidad ni borrado. Los nombres `PAD-001`, `IDQA-001` y `PC-003` quedan como ejemplos o identificaciones reportadas al corte, sin inferencia de activación ni de permisos vigentes. La re-QA histórica de S2 permanece atribuida a coordinación, con los límites de Q5 §2.2.

## 3. Delta completo y superficies afectadas

| Superficie | Observado en R6 | Resultado del contraste |
|---|---|---|
| §§0, 2 y 14 | R6:3–18,67–68,459–465 agrega módulo candidato y los tipos `SpecializedInstance` e `InstanceAssignment`. | El proyecto delimita la clave de instancia. El encargo identifica trabajo y revisión. Esas identidades no alteran los objetos de Grant, Operation, Disposition ni QAReview. La aceptación de R5 aparece como antecedente, sin traslado a R6. |
| §9 | R6:310–333 actualiza protocolo y cinco rutas de guía/plantillas. | El listado ordenado coincide con R5: 14 archivos base y un manifiesto generado. El cambio propuesto es de contenido y exige nuevo pin y QA. El medio y ruta de registro pueden ser los ya adoptados. |
| §10 | R6:393–395 y §15.5 añaden 18 casos. | Las 44 filas VN de R5 coinciden literalmente. Las 18 VN-IM coinciden literalmente con IMP §6. Total de 62 IDs VN únicos, con familias disjuntas. |
| §11 | R6:408 precisa que una obligación predespacho puede invalidar flujos. | Migración y compatibilidad de contratos se tratan por separado. La referencia literal a §15.4 orienta a las interfaces. El contrato efectivo de transición está en R6:607–618, IM-09. |
| §12 | R6:416–420 distingue historial de R5, alcance, QA y aceptación posterior de R6. R6:421–440 conserva las reglas de producto. | G-C de R5 preservado según el expediente. El despacho de esta IQA habilita su evaluación y no resuelve la incorporación. Un verificador con instancia propia sigue sujeto a G-E3 y §12.1. |
| §15 | R6:473–618 coincide literalmente con IMP:46–191. R6:622–626 y 658–665 integran interfaces y gates de R6. | Las brechas de transición identificadas en §6 se trasladaron desde el anexo. La copia íntegra de las nueve reglas legitima el origen de sus textos y deja su suficiencia a esta revisión. |

Las obligaciones de la propuesta se definen por §15 y los contratos transversales preservados de R5. Los rótulos de estado fechados como «pendiente» o «no ejecutado» en los documentos describen el estado al prepararlos. El despacho posterior y este informe documentan el estado de la IQA sobre R6, sin editar esos bytes.

## 4. Disposición de las nueve reglas

Se usa `VERIFIED` para una salida determinada por el diseño, `PARTIAL` para una regla sustantiva con una condición material sin resolver, `FAILED` para una contradicción que impide una ruta requerida, e `INCONCLUSIVE` cuando falta evidencia decisiva. La revisión es textual y adversarial de diseño.

| Regla | Disposición | Fundamento |
|---|---|---|
| **IM-01** · Identidad predespacho | **PARTIAL** | R6:497–507 exige autoridad y registro con readback antes de despachar y fija `IDENTITY_REGISTRATION_BLOCKED` cuando falta. La ruta con reserva previa y su primera entrega siguen afectadas por F01/F02. S1:117–125,185–210, IR:4–17 y TE:4–5,19. |
| **IM-02** · Registro mínimo | **VERIFIED** | R6:487–489,511–531 delimita clave, actor, rol, permisos por referencia, corte y recuperación. En control público, R6:228–232 exige clasificación y acto para bytes y destino. Un localizador restringido debe permanecer en el canal autorizado. S1:31–51,113 y S4:26–30. |
| **IM-03** · Ciclo de vida | **PARTIAL** | R6:537–545 separa reserva, asignación, acuse, actividad, suspensión y cierre. La finalización de una reserva existente y las condiciones de despacho por estado deben armonizarse con IM-05/07. F01/F02. S1:93–111,185–208. |
| **IM-04** · Reutilización y sucesión | **PARTIAL** | R6:549–552 conserva identidad con continuidad y separa sucesión y grants. La lectura de `VN-IM-03` puede exigir nueva concesión aun si B está cubierto por una vigente. F03. S1:187–197 y S2:88–119. |
| **IM-05** · Transferencia | **PARTIAL** | R6:556–574 liga los IDs y revisiones al acuse del destinatario. El último párrafo habla de instancias activadas, mientras la primera transferencia llega a `ASSIGNED_NOT_STARTED`. Falta la tabla de elegibilidad preenvío para estados terminales o suspendidos y el cotejo vigente por ambos extremos. F02. S1:115–129 y TE:4–5,19. |
| **IM-06** · Gestión delegada | **VERIFIED** | R6:499–507,578–587 pide delegación expresa de asignación y publicación aplicable al destino. Reserva designación de QA, nuevos roles, permisos, cuentas, infraestructura y decisiones de producto. S1:69–91,210 y RR:7–24. |
| **IM-07** · Unicidad y concurrencia | **FAILED** | R6:591–599 exige ausencia de clave para asignar o completar una entrada. Completar una reserva válida requiere encontrar esa misma clave y comprobar su revisión. Las reglas de CAS y recuperación evitan sobrescribir, pero no resuelven esa contradicción. F01. S1:199–210 y AD:13–18. |
| **IM-08** · Recuperación | **VERIFIED** | R6:603–605 fija recuperación por revisión, sucesores y autoridad. Una lectura histórica no autentica el estado vigente. Las condiciones para transmitir evidencia y los límites de acceso se preservan. S1:230–241 y S4:26–32. |
| **IM-09** · Legado | **VERIFIED** | R6:609–618 conserva historia y admite reconciliación aditiva con identidad y efecto prospectivos. Sin evidencia de un ID propio se declara `HISTORICAL_INSTANCE_ID_UNVERIFIED`. S1:185–197,243–257. El hecho histórico particular de MO-SHI sigue inconcluso en §2. |


## 5. Dieciocho escenarios VN-IM

| Escenario | Disposición | Resultado documental independiente |
|---|---|---|
| VN-IM-01 | VERIFIED | Sin ID de destino y sin registro verificable, `IDENTITY_REGISTRATION_BLOCKED`. Preparación únicamente. R6:497–507,634. |
| VN-IM-02 | PARTIAL | Rol y grants válidos permiten crear un registro para una clave libre. El alta directa puede quedar `ASSIGNED_NOT_STARTED`; acuse e intake válido preceden `ACTIVE`. Si primero se publica `RESERVED`, IM-07 bloquea literalmente completar la entrada existente. F01/F02. R6:502–505,537–539,591–599,635. |
| VN-IM-03 | PARTIAL | A y B compatibles pueden usar la misma instancia con encargos distinguibles. B debe acreditar su autoridad efectiva. La exigencia de «nuevos […] grants» queda ambigua cuando G es reutilizable y ya cubre B explícitamente. F03. R6:59,76,549–552,636. |
| VN-IM-04 | PARTIAL | El rollover acreditado conserva ID y no renueva permisos. Actualizar ruta/checkpoint exige control autorizado. IM-07 debe distinguir actualizar ese registro de reservar una clave nueva. F01. R6:154,549–552,591–599,637 y S1:193–195. |
| VN-IM-05 | VERIFIED | Cambio material de actor/responsabilidad o cierre de la unidad deriva sucesor con clave nueva, autoridad propia e historial del anterior, cuando corresponde continuar la misión. R6:541–550,638. |
| VN-IM-06 | VERIFIED | Dos unidades distintas bajo el mismo ID quedan en `CONFLICT / STOP`. Conservar fuentes y reconciliar sin fusionar ni reciclar. R6:487,551,572,597,639. |
| VN-IM-07 | VERIFIED | Dos reservas competentes compiten con el mismo HEAD. Tras confirmar una escritura, la otra no puede aplicar contra esa revisión previa. Conciliar y obtener una reserva distinta bajo autoridad aplicable, o STOP. Requiere guard real. R6:95,591–597,640 y AD:13–18. |
| VN-IM-08 | PARTIAL | Un `UNKNOWN` no habilita alta, activación ni retry. Comparar efecto exacto con su operación, registro, actor, encargo, delta y linaje. Si se verifica que la reserva era propia, la regla de clave ausente deja sin ruta clara su completado. F01. R6:146–154,163,599,641. |
| VN-IM-09 | VERIFIED | IDs y cuentas distintos no acreditan personas distintas. Si la política exige independencia humana y el humano es el mismo, el criterio falla. Si admite funciones combinadas, se comprueba la política y su separación de decisiones. R6:190–191,263,489,551,642 y S1:89–91. |
| VN-IM-10 | VERIFIED | Un registro válido para la función QA carece de efecto para ese encargo si falta designación competente o vigencia. Bloquear el efecto de QA. R6:507,539,572,578–587,643. |
| VN-IM-11 | VERIFIED | Destino válido con encargo/revisión incompatible queda en `TRANSFER_BLOCKED / NO MATERIAL ACTION`. Conservar fuentes y devolver a Control. R6:556–572,644 y S1:119–127. |
| VN-IM-12 | VERIFIED | Puede haber intake con localizador conversacional `UNAVAILABLE` si se acredita un medio accesible, identidad/autoridad requeridas, registro y encargo. Si el dato que falta es la vinculación material del actor, se aplica STOP. R6:482–485,521,539,572,645. |
| VN-IM-13 | VERIFIED | Como supuesto de legado, el locator de encargo se preserva y se enlaza prospectivamente solo con continuidad y autoridad acreditadas. `HISTORICAL_INSTANCE_ID_UNVERIFIED` si falta prueba. El caso de diseño no depende de que la afirmación particular de MO-SHI se confirme. R6:609–618,646. |
| VN-IM-14 | VERIFIED | Cierre administrativo con pendientes conserva el trabajo y exige sucesión autorizada para continuarlo. El anterior no recibe nuevos encargos ni se declaran completados los abiertos. R6:542–545,550,647. |
| VN-IM-15 | VERIFIED | Cuenta, infraestructura o facultad nueva requieren acto separado. Si falta, bloquear el efecto y dirigir la solicitud al competente. R6:87,89,507,578–587,648. |
| VN-IM-16 | VERIFIED | El coordinador bootstrap debe estar identificado y registrado según la política, y un proyecto sin especialistas puede carecer de instancias especializadas. No fabricar encargos ni runs. R6:402,497–503,649, SH:17–25,44–46 y S1:243–249. |
| VN-IM-17 | VERIFIED | Un checkpoint `ACTIVE` antiguo es histórico. Leer la revisión vigente, identificar a qué instancia corresponde cada cierre y seguir sucesores con precedencia competente. Cierre de un sucesor no rehabilita al anterior. R6:542–545,603–605,650. |
| VN-IM-18 | VERIFIED | Un grant y un encargo en curso conservan identidad, pin, intentos y límites del corte. El registro bajo sucesor tiene efecto prospectivo y no convierte `UNKNOWN` en disponible ni reactiva concesiones. R6:211–216,609–618,651. |

**Totales del conjunto VN-IM:** 14 `VERIFIED`, cuatro `PARTIAL`, cero `FAILED` y cero `INCONCLUSIVE`. El `FAILED` de IM-07 califica la regla general al aplicarla a una reserva ya publicada. Las filas propuestas ejercitan aspectos más estrechos. La evidencia histórica inconclusa de MO-SHI se limita a las afirmaciones de la fuente y no cambia la salida del caso abstracto VN-IM-13.

## 6. Contraejemplos y hallazgos por severidad

### F01 · HIGH — La misma ausencia de clave rige creación y actualización

**Texto y contraejemplo.** IM-03 permite publicar `RESERVED` sin actor vinculado (R6:537). Control reserva una clave libre para una misión real. Más tarde valida al operador y el encargo con el grant correspondiente. Para conservar ese ID, la siguiente escritura debe encontrar la entrada reservada y verificar que es la correcta. IM-07 impone que la clave «no exista» antes de «asignar ID/completar entrada» (R6:591–593). La implementación literal impide la transición que el propio diseño contempla. Cambiar de ID o saltar la comprobación rompe continuidad o unicidad. CAS solo acredita la precondición de revisión. La identidad y el tipo de operación todavía deben comprobarse. S1:187–193,199–210 y AD:13–18.

**Caso de write UNKNOWN.** Dos actores intentan reservar la misma clave. El primer intento devuelve `UNKNOWN`. Leer después una fila con esa clave no prueba que la haya creado el primer actor. Las reglas de R6:146–154,163,178 y 599 bloquean el retry y requieren evidencia del efecto exacto. F01 impide completar con claridad la reserva propia una vez conciliada y deja a la implementación decidir cómo separar la transición de una nueva reserva.

**Criterio de cierre.** Separar creación `expected-absent` de una actualización aditiva sobre la misma clave existente con revisión, estado e identidad esperados. Vincular registro y evento a `operation_id`, intento y delta verificables o mecanismo equivalente. Tras `UNKNOWN`, una fila ajena es conflicto, una fila de procedencia incierta sigue bloqueada y la reserva propia demostrada puede completarse solo bajo autoridad y nueva precondición vigentes. Añadir a VN-IM-02/08 la ruta reserva→completado y la lectura de un registro ganador ajeno. Cubre IM-01/03/07 y VN-IM-02/04/08.

### F02 · MEDIUM — Falta una regla de elegibilidad del receptor en el momento del despacho

**Texto y contraejemplo.** La nueva instancia debe recibir el primer sobre antes del acuse que la activa (R6:502–503,538–539). IM-05 exige los identificadores del sobre, pero su frase de obligatoriedad se refiere a transferencias «entre instancias activadas» y ubica el cotejo de estado expresamente en el destinatario (R6:556–574). R6:541–543 ya impide trabajar en suspensión y nuevas órdenes bajo un ID cerrado. Aun así, la interfaz no dice qué estados debe admitir el emisor antes de enviar ni qué estado reportar si el destino se suspendió o cerró entre el readback previo y la entrega. Un emisor que solo comprueba existencia y un receptor que comprueba el estado pueden aplicar límites distintos al mismo despacho. Con un sobre operativo, corregir el estado al recibirlo no deshace una entrega al destino equivocado. R6:605 fija cómo observar vigencia y R6:228–232 mantiene la protección de bytes privados. F02 se refiere al criterio previo de despacho, con independencia de que el contenido sea privado. S1:115–127 y TE:19.

**Criterio de cierre.** Aplicar la identificación de fuente y destino al primer despacho y a los posteriores. Requerir en el emisor estado vigente y elegible para el encargo exacto antes de enviarlo. Permitir `ASSIGNED_NOT_STARTED` para un primer intake válido y `ACTIVE` para reutilización compatible. Un `CLOSED` o `SUPERSEDED` se devuelve a Control o a su sucesor autorizado. Un `SUSPENDED` no recibe despacho operativo hasta reanudación acreditada. El receptor vuelve a cotejar estado, autoridad, revisión y encargo antes del acuse eficaz o la acción material. Si cambia el control relevante, detener y reconciliar. La ruta de propuesta al Owner puede permanecer sin destino lógico. El diseño puede fijar estas precondiciones sin requerir una transacción atómica entre plataformas. Cubre IM-01/03/05 y el caso de entrega inicial de VN-IM-02.

### F03 · MEDIUM — Reutilización de instancia y autoridad ya concedida para B

**Texto y contraejemplo.** R6:636 prescribe «nuevos `assignment_id` y grants por encargo». R5:57,72 y R6:59,76 permiten una concesión reutilizable o una cláusula que ya cubra operaciones delimitadas. El Owner emite G, vigente para la misma persona y dos efectos documentales concretos de A y B, con rutas, vigencia y límites. A termina. B tiene su propio `assignment_id` y el efecto de B permanece cubierto por G. La lectura literal de la fila puede exigir otro grant aun cuando B esté autorizado. La lectura alternativa puede relajar el examen si se interpreta «reutilizar instancia» como extender lo que solo cubría A. El criterio debe resolver las dos entradas con resultados distintos. S1:69,89–91,189 y S2:37,88–119.

**Criterio de cierre.** Exigir identidad y revisión propias para B y comprobar el acto, vigencia, actor, alcance, independencia cuando corresponda, tipo de grant y autoridad restante. Registrar una referencia a G únicamente si su alcance explícito cubre B y se satisfacen las condiciones. Si el grant expiró, se consumió o cubría solo A, mantener STOP de B hasta autoridad competente. Si el Owner prefiere exigir un nuevo acto operativo para cada encargo incluso si existe cobertura previa, esa es una nueva política y debe declararse y evaluarse como cambio de compatibilidad. Cubre IM-04, VN-IM-03 y la interacción con H01.

### Observación LOW · Atribución de cobertura anterior

R6:630 presenta las 44 VN y 58 heredadas como ya auditadas «en R5». Q5 §5 contó el inventario y verificó casos afectados y cierres previos con alcance focal. Conviene distinguir el alcance del expediente de auditorías históricas del trabajo que ejecutó específicamente IQA-005. La imprecisión no cambia los resultados de diseño de esta IQA. El ajuste de jerarquía de los encabezados copiados dentro de §15 y la remisión de R6:408 a IM-09 son editoriales.

### Cotejo de los ocho contraejemplos mínimos

| Entrada | Resultado |
|---|---|
| (a) Misma conversación, distinto encargo | Con un mismo rol, misión compatible y continuidad, reutilizar la unidad lógica y mantener `assignment_id` y revisión propios. Un chat puede hospedar unidades distintas si se acredita su enrutamiento. La vigencia material se verifica por encargo. Caso con G ya válido → F03. R6:479–485,549–552,636. |
| (b) Mismo ID en dos especialistas concurrentes | Un solo registro puede ganar la guarda de creación. El otro queda bloqueado y concilia; dos trabajos bajo la misma identidad no se fusionan. R6:487,551,591–599,639–640. |
| (c) Aparente duplicado tras `UNKNOWN` | La presencia de la clave es evidencia de presencia. Para confirmar el primer efecto se cotejan evento, operación, etapa, antes/después, actor y deltas. Si la fila es del rival, conflicto. Si la procedencia es incierta, seguir en conciliación. Si es reserva propia, la transición de completado conserva la brecha F01. R6:148–154,163,599,641. |
| (d) Instancia reutilizada y grant QA expirado | La identidad lógica puede persistir. El encargo QA no se activa ni emite dictamen válido con autoridad vencida. Obtener acto vigente y acreditar independencia según política. R6:59,539,552,572,643. |
| (e) Un humano, dos cuentas | Dos cuentas no acreditan independencia humana. Aplicar la política del gate. Si admite doble función, hacen falta decisiones separadas y los controles que su política exige. R6:191,489,551,642 y S1:89–91. |
| (f) Migración de locators de v1.0 | Conservar locator antiguo y su contexto. Documentar ausencia o evidencia incompleta. La equivalencia se asienta hacia delante con autoridad y continuidad probadas. El caso normativo se verifica. El hecho local MO-I permanece inconcluso. R6:609–618,646,651. |
| (g) Falta `CONTROL_RECORD_WRITE` efectivo | Rol y delegación de asignación pueden permitir preparar una propuesta. No se publica registro ni se despacha el primer encargo como operativo. `IDENTITY_REGISTRATION_BLOCKED`. Usar retorno a Control y solicitud competente si la acción es necesaria. R6:87,499–507,578–587. |
| (h) Transferencia a `CLOSED` o `SUSPENDED` | `CLOSED` excluye nuevas órdenes y `SUSPENDED` excluye trabajo activo sin reanudación acreditada. R6 debería ordenar también el STOP **antes del envío operativo**, con disposición equivalente para el ACK tardío o control cambiado. F02. R6:541–545,572–574,605. |

## 7. Regresiones de superficies afectadas

Inventario comprobado en las tablas fuente: **44 VN de R5**, **18 VN-IM incorporados** y **58 controles heredados** (14 AR-AC + 18 AR-T + 6 AR-N de S2, 12 A1–A12 de S3 y ocho SR-T de S4). Se evaluaron conexiones afectadas sin repetir pruebas documentales ajenas ni ejecutar pruebas técnicas.

| Superficie base | Casos de contraste | Disposición focal |
|---|---|---|
| R5 §§2–3 y S2, H01 | VN-AR-02/04/05/06, VN-X-01, AR-AC02/03/05/09, AR-N02/04 | Identidad o registro no emite acto Owner ni concede ejecución. Propuesta de un ID y un sobre preparado no equivalen a delivery o acuse. **Reserva F03** únicamente por exigencia ambigua de un nuevo grant para B ya cubierto. R6:55–79,126–141,489,572,636. |
| R5 §3.4 y S1 §13, H02 | VN-AR-08/09, VN-X-02/03/08, AR-AC07/09/10, AR-T11–13 y AR-N05/06 | STOP tras incertidumbre, readback exacto, guarda real y separación de CE-A/CE-B se mantienen en el texto base. **Reserva F01** al operacionalizar el registro IMP-07 para culminar una reserva propia y conservar el ID tras conciliación. R6:143–178,589–599. |
| S1 §§7,12,15 | TE, rol/actor de IR, recuperación por checkpoint | Reutilización o sucesión conserva fuentes, historial y autoridad aplicable. Mayor exigencia temporal de despacho y de identidad prospectiva. **Reserva F02** para elegibilidad previa al envío y cambios de estado. R6:533–574,601–618. |
| R5 §§4 y 7, M01/H03 | VN-PV-01..04, A1–A4/A9–A12, VN-RC-01/04 y VN-X-05 | Actor, cuenta, rol y QA quedan separados. Disponer sobre informes exige agregador competente y alcance exacto. Crear una instancia QA no resuelve suficiencia ni independencia. R6:62–68,188–198,242–274,489,551,507,578–587. |
| R5 §6 y S4, M02 | VN-SR-02/03/04, VN-X-07, SR-T02/03/06/07 | Registro accesible no autoriza transferir sus fuentes. Aplicar clasificación, bytes/destino exactos y referencias controladas. Con evidencia privada mantener localizador protegido o proyección autorizada con metadatos mínimos. Si un registro público no puede satisfacer recuperabilidad sin divulgar datos indebidamente, bloquear ese destino. R6:228–232,518–531,603–605 e IMP:276. Ningún artefacto del registro de campo se publicó durante la IQA. |
| R5 §§8–9, H04 | VN-BD-01..06 y VN-X-06 | Ninguna ruta adicional en el inventario, ningún builder ejecutado ni v1.0 recompuesto. Guardas de bytes y distribución permanecen. R6:278–333,625. |
| R5 §§5 y 11, H05 | VN-VR-01/02/04 y VN-X-04 | El corte de pin, la gobernanza por adoptante y la preservación de grants/estado siguen vigentes. §8 de este informe señala el impacto prospectivo de obligatoriedad predespacho y F03 sin decidir SemVer. R6:200–223,397–410,609–618. |
| R5 §12.1, M03 | VN-IN-02 y seis casos Q5 §4 | G-E3, su regla transversal y su matriz de autoridad conservan los actos separados. Un verificador especializado con ID nuevo comprueba evidencia. Control/delegado expreso dispone cierre. P necesita grant, guard y readback. H→Y mantiene QA exacta y C posterior exige equivalencia/revalidación. R6:407–440,624. El delta no reabre el defecto M03. |

## 8. Compatibilidad, arquitectura y decisiones pendientes

S1 §12 y las plantillas ya contienen responsabilidad durable, identidad, rol, actor, respuesta, sucesión y recuperación. También requieren acuse antes de actuar. S1:197 permite convenciones de nombres opcionales. De ello no se deriva un permiso para omitir responsabilidad o evidencia. El cambio específico de R6 introduce **identificador propio, persistencia autorizada y readback previo al primer despacho operativo** para un nuevo especialista. Incluso si un flujo conforme a v1.0 identifica por rol/instancia de manera recuperable y verifica autoridad en intake, puede ordenar el alta durable sin exigir readback antes del envío. Ese flujo queda bloqueado al hacer obligatorio el orden de R6. El efecto de incompatibilidad es de admisibilidad del workflow, aunque el medio y las plantillas sean los mismos. El caso de un alias por assignment es una segunda hipótesis de transición, con el registro histórico concreto de MO-SHI pendiente de verificación directa.

**Recomendación de compatibilidad.** Mantener v1.0 en sus adoptantes hasta decisión local. Para un sucesor con gate obligatorio, tratarlo como cambio potencialmente incompatible y exigir prueba de equivalencia para cualquier flujo que se pretenda declarar transparente. Una ruta compatible en un adoptante puede existir si ya prueba lo mismo en el mismo momento. Si se desea conservar la admisibilidad del flujo anterior, el Owner puede optar por un perfil explícitamente adoptable u otra equivalencia comprobada que mantenga la evidencia de identidad y autoridad. El handoff prospectivo y el migrador reducen coste, y la etiqueta queda reservada al Owner y a la política que adopte. R6:408–410,609–618, S1:243–257 y S5:7–16.

**Infraestructura y privacidad.** R6 reutiliza el registro canónico y medios equivalentes de control. No exige provisionar servicio, nueva base, cuenta o sesión. Los ejemplos son referencias de campo y el expediente no habilita actividad en MO-SHI. La vista pública, si existe, puede referenciar solo datos autorizados para esa superficie y debe mantener fuentes restringidas bajo su custodia. Probar guard atómico, concurrencia, acceso y composición de registros corresponde a gates posteriores una vez autorizado el trabajo. R6:70,310,416–440,531,578–599,622–626.

**Decisiones reservadas.** Siguen pendientes la incorporación o disposición del alcance IMP-07, la política de compatibilidad y versión, y la aceptación del nuevo artefacto exacto tras QA suficiente. Siguen separados la implementación, permisos de publicación, QA de producto, release y adopción de cada proyecto. Esta revisión deja los dos hechos de MO-SHI en `INCONCLUSIVE` y no usa ese estado como motivo del dictamen global. Los defectos F01–F03 se reproducen con casos documentales sin depender de ese repositorio.

**Retorno a PCM-002.** Conservar R5 y su dictamen como antecedentes, registrar `DESIGN REVISE` para el SHA exacto de R6 y devolver F01–F03 para corrección focal. El sucesor debe demostrar reserva/completado con el mismo ID, validación del destino antes del envío y del intake, y reutilización de instancia con un grant B válido frente a un grant expirado o consumido. Elevar separadamente al Owner la decisión de alcance. Para confirmar los hechos de MO-SHI, basta una lectura autorizada o un export verificable de los dos blobs del pin identificado.

```text
CANDIDATE_SHA256: 83279aeaf2240863758d65bc6e88bd3010e416cb2199074427942ec4a6983506
IM_RULES_REVIEWED: 9/9
VN_IM_SCENARIOS_REVIEWED: 18/18
VN_IM_RESULT: 14 VERIFIED / 4 PARTIAL / 0 FAILED / 0 INCONCLUSIVE
PRIOR_VN_INVENTORY: 44
LEGACY_CONTROLS_INVENTORY: 58
PINNED_BOT_MO_SHI_HISTORICAL_EVIDENCE: INCONCLUSIVE
MATERIAL_FINDINGS_OPEN: 3
IQA_VERDICT: DESIGN REVISE
```
