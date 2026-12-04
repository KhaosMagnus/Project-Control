# Project Control Master — Dictamen independiente de R7

**Encargo** `PCM-P1-VNEXT-DES-007-IQA-007`  
**Fecha** 4 de diciembre de 2026  
**Retorno** PCM-002 / Project Control Master  
**Autoridad** Despacho directo del Owner, `GRANTED` para re-QA documental independiente, focal y de solo lectura, con informe como entregable.  
**Candidato** R7, 112 496 bytes, SHA-256 `555857648da6389cdc50dd00a82f76c925b16e56695e6da49c52fb3f1f46bc89`.  
**Independencia** Revisión del texto y de la evidencia por una instancia distinta de la autora de R7. La elegibilidad para revisar PR y la independencia humana o técnica quedan fuera de la acreditación de este informe.

## 1. Dictamen

**`DESIGN REVISE` para R7.** F01 y F02 quedan cerrados en diseño. F03 queda parcial. La ruta solicitada de reutilización con un grant vigente que cubre B funciona, pero IM-04 condiciona la referencia a todo grant existente a que sea reutilizable. Eso deja sin una salida inequívoca a B cuando cuenta con un `ONE_SHOT` propio, vigente y disponible. Además, la matriz principal de gates dirige la re-QA y la eventual decisión al SHA de R6, mientras §15.6 dirige ambos actos a R7.

| Hallazgo de IQA-006 | Severidad original | Disposición en R7 | Evidencia decisiva |
|---|---|---|---|
| F01 · Creación frente a completado y actualización | HIGH | **CLOSED DESIGN** | IM-07 distingue ausencia para crear y presencia con identidad, operación y revisión para completar. Resuelve reserva propia, ajena e incierta y conserva el ID en rollover. R7:497–507, 538–546, 592–602, 638, 640, 643–644. |
| F02 · Elegibilidad del destino al despachar | MEDIUM | **CLOSED DESIGN** | El emisor verifica elegibilidad, autoridad, revisión y ruta antes de enviar. El receptor revalida antes del acuse eficaz y vuelve a inspeccionar si cambia el control relevante. La custodia de los bytes queda sujeta a su autorización de transporte. R7:232–236, 503–506, 538–546, 557–577, 647, 650. |
| F03 · Grant aplicable a un B distinto de A | MEDIUM | **PARTIAL** | Se admite G reutilizable que cubra expresamente B y se bloquean los supuestos insuficientes. La redacción de IM-04 alcanza también a una concesión independiente y disponible emitida solo para B. Hallazgo N01 abajo. R7:59–60, 76, 91, 145–151, 540, 550, 573, 639, 646. |

La comprobación histórica de Bot MO-SHI queda `INCONCLUSIVE` por fuente. El dictamen se sostiene en las reglas y los contraejemplos de los bytes verificados de R7.

## 2. Fuentes e integridad

### 2.1 Transferencia

Los ocho miembros superaron el control CRC del ZIP. Los siete archivos enumerados en el manifiesto coincidieron con sus SHA-256. Se aplicó el parche a los bytes verificados de R6 en una copia temporal sin relajar el contexto del parche. El resultado coincidió byte por byte con R7 y reprodujo su SHA-256. La lectura, la extracción y el cotejo preservaron los originales.

| Clave | Archivo | Bytes | SHA-256 calculado |
|---|---|---:|---|
| R7 | `PCM-P1-VNEXT-DES-007_R7_IMP07_FOCUSED_CORRECTIVE_SPEC_2026-12-03.md` | 112 496 | `555857648da6389cdc50dd00a82f76c925b16e56695e6da49c52fb3f1f46bc89` |
| R6 | `PCM-P1-VNEXT-DES-006_R6_PROPOSED_IMP07_INTEGRATED_SPEC_2026-12-03.md` | 102 450 | `83279aeaf2240863758d65bc6e88bd3010e416cb2199074427942ec4a6983506` |
| Q6 | `PCM-P1-VNEXT-DES-006_IQA-006_INDEPENDENT_REPORT.md` | 34 838 | `7cbcf730c0a90c11764e99aa92867c124a0b04317f2135ea4063ee3714a4cb31` |
| R5 | `PCM-P1-VNEXT-DES-005_R5_FOCUSED_CLOSURE_CORRECTIVE_SPEC_DRAFT_2026-12-02.md` | 80 424 | `25e0618857fb42d71a1c74157c9b977d55954feab944c6d9bb409b667ada47ea` |
| IMP | `PCM-IMP-07-DES-001_DYNAMIC_SPECIALIZED_INSTANCE_MANAGEMENT_2026-12-02.md` | 31 038 | `4c03181b6c91819aa6903798a546a87f874dc32f2c859938878edf8a2a2abacf` |
| Delta | `PCM-P1-VNEXT-DES-007_R7_VS_R6.patch` | 34 868 | `6e3240b96d3cdc3edb91426b51c2ac0de7c004b25b7e3874dbb05a545b89cece` |
| D | `PCM-P1-VNEXT-DES-007_IQA-007_PREPARED_READ_ONLY_ASSIGNMENT.md` | 5 638 | `562228045a90988755c919324fff662c852aa8af185bd8227c3a96d5d4e60db3` |
| M | `PCM-P1-VNEXT-DES-007_IQA-007_PREPARED_TRANSFER_MANIFEST.sha256` | 897 | `aa233db523778a7ba2448e3b7f82c449de2180fd49cb4bcfd0f4a14a8e62d437` |
| ZIP | `PCM-P1-VNEXT-DES-007_IQA-007_PREPARED_TRANSFER.zip` | 148 724 | `07dbbba5f59bd56b52d905bdc640f171509cd75865437991dea96f2782031375` |

Las referencias de documento y línea remiten a esas copias exactas. Q6:112–130 fija los criterios de cierre de F01–F03. La matriz de autor de R7 se usó para ubicar cambios. La prueba de cada disposición se obtuvo del texto operativo, los contratos transversales y los casos de contraste.

### 2.2 Pines externos

Se recuperaron en lectura los commits `6d6f3639bc0cb84bc76845ad66f859e3fa1117bb` (main histórico), `e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6` (DEV) y `c5f23b9b1533e616a1593d2b74ae35beb696f026` (META) de `KhaosMagnus/Project-Control`. Para cada archivo verificado se obtuvieron los bytes por ruta y commit, se recalculó su Git blob SHA-1 y se cotejó con el valor del conector y, cuando constaba, con el valor del expediente. MO identifica el commit histórico `2477f1d819eedfafa5512e72948e3f9df5818011` de `KhaosMagnus/Bot-MO-SHI`.

| Fuente exacta | Pin | Git blob SHA-1 | Verificación y uso |
|---|---|---|---|
| S1 · Protocolo congelado v1.0 | DEV | `1ac3689c1e811d1594291afee6b2c1c6efd093d0` | **VERIFIED**. Autoridad, transferencia, identidad, guarda, recuperación y adopción. [Protocolo](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/protocol/GENERIC_PROJECT_CONTROL_PROTOCOL-v1.0.md) |
| S2 · Gate de autorizaciones R2 | META | `3e817012a1207eec3fe20a058333724b13b20506` | **VERIFIED**. Reglas de grant y 38 controles en fuente. [Autorizaciones](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/planning/PCM-GOV-AUTHREQ-DES-002_R2_AUTHORIZATION_GATE_CORRECTIVE_CANDIDATE_2026-11-22.md) |
| S3 · Procedencia R3 | META | `9ed659715a47a199df4b21005382c68678958dc8` | **VERIFIED**. Atribución por afirmación y doce criterios. [Procedencia](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/records/provenance/PCM-GOV-PROV-DES-003_ATTRIBUTION_CONTRACT_R3_CORRECTIVE_DRAFT_2026-11-20.md) |
| S3-A · Constancia de aceptación local | META | `107aab1f7332849385737655bb171da1b712980a` | **VERIFIED** para la constancia. El acto que relata es evidencia secundaria para esta instancia, según S3-A:8, 20–24 y 32–38. [Constancia](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/records/provenance/PCM-GOV-PROV-R3-ACCEPTANCE-001_LOCAL_OWNER_DECISION_RECORD_2026-11-21.md) |
| S4 · Recuperación documental | META | `3b83f096e4d5f2f534db116239fae6bdc76902b2` | **VERIFIED**. Recuperación, custodia, clasificación y ocho casos. [Guía local](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/planning/PCM-GOV-RECOVERY-SOURCE-001_PROJECT_LIBRARY_DISCOVERY_CONTROL_2026-11-22.md) |
| S5 · Política SemVer propuesta | META | `c03dee5fad56a09113741b0cda33065fff374221` | **VERIFIED**. Propuesta de versionado con adopción pendiente en el pin. [Propuesta](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/proposals/PCM-VERSIONING-001_SEMVER_POLICY_PROPOSAL_2026-11-22.md) |
| S6 · Extracción portable | META | `14e2afa2ce8e3d7ecf6fcf14dd87870294c2aafa` | **VERIFIED**. Diagnóstico histórico. [Preflight](https://github.com/KhaosMagnus/Project-Control/blob/c5f23b9b1533e616a1593d2b74ae35beb696f026/planning/PCM-P1-PREP-001_PORTABLE_BOOTSTRAP_EXTRACTION_READINESS_2026-11-22.md) |
| S7 · Builder legado | DEV | `83a580f9d2339e566ea2a2ceddfa98b39f9ef07f` | **VERIFIED** para identidad documental. [Builder histórico](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/legacy/build_package_yu3doh_v1.py) |
| IR · Registro de instancias | DEV | `8a7a5d5231d9ac53aaeb2f40993e2f0040a18027` | **VERIFIED**. Identidad, rol, actor, autoridad y recuperación. [Plantilla](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/templates/INSTANCE_REGISTRY.md) |
| TE · Sobre de transferencia | DEV | `b46aa8896d50db18d6c96177b8285fcf048f71a0` | **VERIFIED**. IDs por extremo, revisión, alcance y acuse. [Plantilla](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/templates/TRANSFER_ENVELOPE.md) |
| RR · Registro de roles | DEV | `81002c375212530db94be5eb4faf61f2da9c793b` | **VERIFIED**. Asignación y competencias. [Plantilla](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/templates/ROLE_REGISTRY.md) |
| PS · Estado del proyecto | DEV | `3ff9aba4a285e2d1a834db4d4fd3e874f032cd20` | **VERIFIED**. Rutas y control reintegrables desde el pin. [Plantilla](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/templates/PROJECT_STATE.md) |
| SH · Guía de arranque | DEV | `96c3f6d5403ff7857f94c32b8fa4ceb5499edd31` | **VERIFIED**. Identidad bootstrap, registro, guard y readback. [Guía](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/START_HERE.md) |
| AD · Adaptador GitHub | DEV | `e2e563106a29ff3ae63a71009ad20035de906b09` | **VERIFIED**. Guarda efectiva y comprobación posterior, AD:13–18. [Adaptador](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/adapters/GITHUB_DEFAULT.md) |
| MO-I · `INSTANCE_REGISTRY.md` | MO | `b8e714f8e9aecdcb365b1e458f0ed36a790bdb33` esperado | **INCONCLUSIVE**. Las consultas de ruta al commit y de blob devolvieron 404. [Ruta fijada](https://github.com/KhaosMagnus/Bot-MO-SHI/blob/2477f1d819eedfafa5512e72948e3f9df5818011/INSTANCE_REGISTRY.md) |
| MO-S · `PROJECT_STATE.md` | MO | `b5fbfc9afffea935d07ef1d432cb68793fbafeb4` esperado | **INCONCLUSIVE**. Las consultas de ruta al commit y de blob devolvieron 404. [Ruta fijada](https://github.com/KhaosMagnus/Bot-MO-SHI/blob/2477f1d819eedfafa5512e72948e3f9df5818011/PROJECT_STATE.md) |

La consulta del commit MO también devolvió 404 y la vía web directa no dio acceso a los dos archivos fijados. IMP:39–40 y R7:682 son fuentes secundarias para esta IQA sobre el locator histórico y el pin local. La recuperación reportada por coordinación es compatible con diferencias de acceso. El 404 solo establece el resultado de estas consultas. La situación actual del proyecto, la activación de los ejemplos `PAD-001`, `IDQA-001` y `PC-003`, y sus permisos vigentes quedan fuera de la comprobación.

El despacho de IQA-007 fue un acto observado en el turno del Owner. El ZIP contiene R5 exacto y el informe original Q6. La aceptación G-C de R5, el PASS de IQA-005 y la autorización de preparación de IMP-07 se consignan con la atribución de Q6:51–53 y R7:7–9. La fuente primaria del acto G-C y los originales de IQA-005 y de las re-QA históricas S2 no forman parte de la transferencia IQA-007. Los bytes de una constancia o un informe acreditan su texto dentro del alcance de esa fuente.

## 3. Verificación por regla IM

`VERIFIED` significa que el texto determina una salida documental para los casos examinados. `PARTIAL` señala una ruta material ambigua. Los resultados son de diseño.

| Regla | Resultado | Fundamento |
|---|---|---|
| IM-01 · Identificación previa | VERIFIED | Verifica delegación, registro vigente, clase de alta, readback y control antes de la salida. Sin base de alta corresponde `IDENTITY_REGISTRATION_BLOCKED`. Ante un destino registrado e inelegible corresponde `TRANSFER_BLOCKED`. R7:497–508. |
| IM-02 · Registro mínimo | VERIFIED | Clave estable, revisión de control, misión, rol, actor, encargo y autoridad recuperables. Los campos registrales se apoyan en eventos y pruebas, y los locators restringidos se someten a §6. R7:487–489, 512–532, 596–598. |
| IM-03 · Ciclo de vida | VERIFIED | Permite alta directa y completado. Limita el primer intake a `ASSIGNED_NOT_STARTED` y un nuevo encargo a `ACTIVE` con B registrado. Reserva, bloqueo, suspensión y estados históricos detienen despacho. La comprobación de qué grant cubre B se resuelve en IM-04, donde se localiza N01. R7:534–546. |
| IM-04 · Reutilización y sucesión | PARTIAL | Mantiene identidad en rollover probado, exige independencia por política y distingue sucesor. Limita demasiado la referencia a un grant ya emitido y exclusivamente aplicable a B. R7:548–553. |
| IM-05 · Transferencia | VERIFIED | Identidades exactas, ruta, revisión de registro, observación vigente, encargo y fuentes de autoridad. Dos controles en momentos distintos y nuevo cotejo antes de actuar si cambia la revisión relevante. Los permisos del efecto se verifican conjuntamente con §§3 y 6. R7:557–577. |
| IM-06 · Delegación | VERIFIED | La asignación y la publicación exigen delegación efectiva para sus respectivos efectos. Facultades QA, cuentas, infraestructura, cierre y release requieren competencia y actos propios. R7:508, 579–590. |
| IM-07 · Concurrencia | VERIFIED | Clase de operación, precondición propia, guard real, evento aditivo y readback exacto. Un update requiere continuidad y revisión compatible. Ante respuesta incierta se aplican §§3.4 y 3.4.1 al efecto exacto. R7:143–178, 592–602. |
| IM-08 · Recuperación | VERIFIED | Checkpoint, actor, autoridad, histórico y sucesión se reconstruyen desde el control. Cada afirmación de estado queda vinculada al corte consultado. R7:604–608 y S1:230–241. |
| IM-09 · Legado | VERIFIED | Reconciliación aditiva, prospectiva y bajo decisión local. Si falta evidencia del ID histórico se conserva `HISTORICAL_INSTANCE_ID_UNVERIFIED`. La falta de los blobs MO no afecta esta regla abstracta. R7:610–621. |

## 4. Dieciocho escenarios VN-IM

Los 18 IDs se preservan una vez cada uno. Cambiaron las filas 02, 03, 04, 07, 08 y 11. Las otras doce se cotejaron con las reglas vigentes del candidato. El resultado de VN-IM-03 incluye el contraste adicional que prueba N01. Las ramas que la fila enumera expresamente sí están resueltas.

| Caso | Resultado | Evidencia y salida |
|---|---|---|
| VN-IM-01 | VERIFIED | Si faltan ID/registro, `IDENTITY_REGISTRATION_BLOCKED` y preparación únicamente. R7:497–507, 637. |
| VN-IM-02 | VERIFIED | `CREATE_ABSENT` puede llegar a `ASSIGNED_NOT_STARTED` directamente o vía `RESERVED` y completado con igual clave. Readback de cada efecto y acuse válido para pasar a `ACTIVE`. R7:538–546, 596–599, 638. |
| VN-IM-03 | PARTIAL | Referenciar G reutilizable expresamente aplicable a B y bloquear G consumido, expirado o solo A. Añadir el caso de `ONE_SHOT` propio, disponible y explícito para B. R7:550, 639. |
| VN-IM-04 | VERIFIED | Rollover conserva ID y grants. Checkpoint y ruta cambian con evento, estado previo, revisión, autoridad efectiva, guarda y readback. R7:550, 553, 597–602, 640. |
| VN-IM-05 | VERIFIED | Cambio material de actor/responsabilidad o continuación después de cierre requiere sucesor autorizado y nueva clave, con preservación de pendientes. R7:543–544, 551, 641. |
| VN-IM-06 | VERIFIED | Dos unidades bajo la misma clave generan `CONFLICT / STOP`. Control reconcilia las identidades preservando las fuentes. R7:487, 552, 599–600, 642. |
| VN-IM-07 | VERIFIED | Una sola creación gana con guard efectivo. El otro actor detiene su operación y retorna a Control. Una nueva clave exige cobertura competente. R7:595–602, 643. |
| VN-IM-08 | VERIFIED | Readback prueba operación propia, operación ajena o evidencia insuficiente. Solo la primera habilita evaluar separadamente el completado con la misma clave y precondiciones actualizadas. R7:596–602, 644. |
| VN-IM-09 | VERIFIED | Dos IDs no acreditan dos humanos. Aplicar la independencia y separación de actos que exige la política. R7:191, 263, 489, 552, 645. |
| VN-IM-10 | VERIFIED | Una instancia QA con grant o rol nominal pero sin designación efectiva para el encargo queda bloqueada. La política de independencia se comprueba aparte. R7:508, 550–552, 573–575, 579–590, 646. |
| VN-IM-11 | VERIFIED | Incompatibilidad detectada al emisor produce `TRANSFER_BLOCKED / NO SEND`. En intake, `TRANSFER_BLOCKED / NO MATERIAL ACTION` y acuse ineficaz. R7:573–575, 647. |
| VN-IM-12 | VERIFIED | Locator conversacional `UNAVAILABLE` admite medio alternativo accesible si se prueba actor, destino, registro, encargo y autoridad. R7:482–485, 522–529, 573–575, 648. |
| VN-IM-13 | VERIFIED | Preservar el locator y aplicar reconciliación prospectiva cuando proceda. El caso concreto de MO permanece inconcluso. R7:610–621, 649. |
| VN-IM-14 | VERIFIED | Conservar pendientes, STOP al predecesor cerrado y transferencia por sucesión autorizada con preflight propio. R7:543–544, 551, 573–575, 650. |
| VN-IM-15 | VERIFIED | Alta lógica con facultades existentes. La ampliación a cuenta, infraestructura o permiso demanda su propio acto. R7:579–590, 651. |
| VN-IM-16 | VERIFIED | Bootstrap con coordinador real y campos completos. Las instancias especialistas nacen con misión efectiva. R7:402, 497–501, 652 y SH:15–25, 36–46. |
| VN-IM-17 | VERIFIED | Un checkpoint antiguo `ACTIVE` queda histórico. Resolver precedencia y cierre mediante el registro vigente y la cadena de sucesión. R7:543–546, 606–608, 653. |
| VN-IM-18 | VERIFIED | Preservar pin, encargo, operaciones abiertas y autoridad del corte. Enlazar identidad prospectivamente sin reactivar grants o incertidumbres. R7:211–216, 612–621, 654. |

## 5. Adversariales y hallazgos

### 5.1 Casos mínimos y contrapruebas

| Caso | Resultado de la lectura adversarial |
|---|---|
| 1 · Reserva nueva y HEAD concurrente compatible | Alta de K en `RESERVED` con operación O1 y readback. Un cambio ajeno compatible de HEAD obliga a releer y comprobar vigencia. Si O1, la reserva y el preestado siguen acreditados, O2 completa K bajo guard actualizado. Si la revisión o el estado material cambiaron, parar y reconciliar. R7:596–600 y S1:201–210. |
| 2 · `CREATE_ABSENT` devuelve `UNKNOWN` y aparece reserva propia | Primero STOP. Verificar O1, intentos, actor, evento, linaje, preestado, delta y refs. Si todo coincide, confirmar únicamente la reserva. Evaluar O2 separado, con autoridad y precondiciones propias, para obtener `ASSIGNED_NOT_STARTED`. R7:148–154, 163, 597–599, 644. |
| 3 · `UNKNOWN` con operación ajena o de origen incierto | Operación ganadora ajena → `CONFLICT / STOP`, sin apropiación de clave. Solo una proyección, linaje dudoso o delta incompleto → `EXECUTION_UNCERTAIN / STOP` mientras se reconcilia. Si el readback demuestra un efecto parcial, aplicar el STOP de §3.4.1. R7:148–152, 167–174, 599, 644. |
| 4 · Rollover de instancia existente | Mismo ID, responsable y continuidad demostrada. Actualizar ruta y checkpoint con revisión y estado previo, guard y readback. Una autoridad vigente que ya cubre la publicación satisface el gate sin concesión adicional. R7:154, 550, 553, 597–602, 640. |
| 5 · Primer envío a `ASSIGNED_NOT_STARTED` | Emisor acredita alta, destino y revisión. El receptor, si sigue siendo elegible, valida la misma asignación y su revisión de control efectiva, y deja acuse identificable. Cualquier escritura de activación se somete a la autoridad y guarda del registro. R7:503–506, 539, 546, 573–575, 638. |
| 6 · `ACTIVE` con B y G reutilizable que cubre B | Registrar B con ID/revisión propios. G puede cubrir A y B si la cobertura de B es expresa, vigente, competente y suficiente para actor, efecto, objetos, condiciones e independencia. Si mantiene autoridad restante, se referencia G. R7:59, 76, 540, 550, 639. |
| 7 · G consumido, expirado o solo A | `BLOCKED_AUTHORITY / NO MATERIAL ACTION` sobre B en las tres variantes. También se bloquea si faltan condiciones, competencia o independencia exigida. La elegibilidad del registro `ACTIVE` no basta para el efecto. R7:91–97, 550, 573–575, 639, 646. |
| 8 · Pasa a `SUSPENDED`, `CLOSED` o `SUPERSEDED` | Cambio visible al emisor antes de salida → `TRANSFER_BLOCKED / NO SEND`. Cambio detectado en intake → `TRANSFER_BLOCKED / NO MATERIAL ACTION`, sin ACK eficaz. Si ya se emitió el ACK y cambia el control material antes de actuar, revalidar y detener el efecto incompatible. R7:542–544, 573–575, 647. |
| 9 · `RESERVED` con encargo aún sin vincular | Preparar propuesta al Owner es admisible. El sobre operativo espera el completado y readback de `ASSIGNED_NOT_STARTED`. `TARGET_INSTANCE=NOT_YET_ASSIGNED` describe la preparación. R7:503–506, 538, 573, 577. |
| 10 · Dos IDs, un humano | Si la política exige personas distintas, el hecho dado incumple el criterio. Si permite funciones combinadas, aún deben acreditarse la política, competencias y decisiones por separado. R7:191, 263, 430, 552, 645 y S1:89–91. |
| 11 · B con `ONE_SHOT` propio y todavía disponible | La regla general permite una primera operación bajo esa concesión. La cláusula específica de IM-04 impide referenciar un grant existente de ese tipo. Resultado no determinado para el despacho de B. N01. R7:59–60, 76, 91, 147, 550, 573. |
| 12 · Fila y evento con resultado `PARTIAL` | Una proyección presente con evento ausente, inesperado o inconciliable no acredita el efecto completo. Mantener STOP del conjunto afectado y aplicar CE-A/CE-B y disposición de recuperación cuando corresponda. R7:152, 156–176, 598–600. |
| 13 · Ruta alterada o bytes privados en tránsito | Si el cambio de ruta/destino o su incertidumbre es observable antes de enviar, parar y comprobar de nuevo destinatario, canal, clasificación y permiso de esos bytes. Si se descubre tras salida, suspender el efecto y reconciliar. La segunda lectura controla el intake, pero los bytes ya transmitidos no se recuperan por rechazar el ACK. R7:232–236, 573–575. |

El criterio de IQA-006 F02 se satisface con controles en ambos extremos y una condición explícita de salida. R7 define el límite del mecanismo en IM-05: una observación puede caducar durante el transporte. Para datos privados, §6 exige permiso para el destinatario y canal efectivos además de la elegibilidad del especialista. La garantía efectiva del medio para entregar al destino comprobado corresponde a la QA técnica posterior. Este resultado documental no certifica atomicidad de transporte ni presume que cualquier canal pueda satisfacer esa condición. Q6:120–124 y R7:232–236, 573–575.

### 5.2 N01 · MEDIUM — Autorización independiente de B con concesión de un solo uso

**Hallazgo material abierto, vinculado al cierre parcial de F03.** IM-04 aplica el «si y solo si» de `REUSABLE_WITHIN_SCOPE` a «un grant existente G» para B (R7:550). Sujeto a cobertura, §§2–3 admiten expresamente una primera operación con un `ONE_SHOT` vigente y disponible. S2:94–107, 113–115 exige una concesión que cubra el nuevo efecto. R6:549 dejaba la reutilización de instancia sujeta a continuidad sin imponer ese filtro de tipo en la regla, aunque su fila VN-IM-03 ya era ambigua sobre cuándo hacía falta otra concesión.

**Contraejemplo.** A concluyó y consumió `GA`. Control registró B, compatible con la instancia `ACTIVE`, con ID y revisión propios. El Owner ya emitió `GB`, `ONE_SHOT` disponible y vigente para la operación exacta de B, con actor, canal y condiciones satisfechos. Referenciar `GB` en el encargo o en el sobre es el primer uso de un acto propio de B. La frase vigente admite bloquear B o exigir otra emisión por el solo tipo de `GB`. Eso afecta un encargo ya autorizado y genera una solicitud redundante.

**Criterio de cierre.** Limitar la exigencia `REUSABLE_WITHIN_SCOPE` al caso en que la misma concesión deba respaldar la ejecución de ambos efectos. Acreditar por separado el grant específico de B, que puede ser `ONE_SHOT` en su primer uso cubierto. Conservar STOP ante consumo, expiración, falta de cobertura o condiciones incumplidas. Añadir las ramas `GB` disponible y `GB` consumido a VN-IM-03 y conservar VN-IM-10 para comprobar designación QA. La verificación común debe considerar tanto la concesión del efecto como las facultades de registrar o transferir, según proceda.

### 5.3 N02 · MEDIUM — La tabla principal dirige los gates de R7 al candidato R6

**Hallazgo material abierto de identidad del gate.** R7:416–417 rotula los antecedentes de R5. En cambio, 418–420 conserva como futuras la aceptación del R6 exacto, la preparación de R6 para decidir alcance y la verificación de R6 para `G-C-IMP07-QA`. En R7:665–669, la re-QA de R6 figura completada con `DESIGN REVISE` y la nueva QA y eventual aceptación están dirigidas a R7. La §14 refuerza la lectura anterior al describir R6 como candidato actual sin QA (459–465). El SHA al que aplica una evaluación o decisión forma parte del criterio del gate, conforme a R7:242–244, 259, 272 y a la propia §15.6.

**Contraejemplo.** Con un informe individual sobre R7 y siguiendo §12 literalmente, el coordinador solo puede aplicarlo al gate si evalúa R6. Un segundo coordinador que sigue §15.6 lo registra sobre R7. Las salidas difieren en el objeto de control y pueden producir un despacho o expediente de aceptación dirigido a la revisión equivocada. La cabecera y el despacho del Owner fijan R7 para esta IQA, de modo que el contraste se pudo completar sobre ese objeto.

**Criterio de cierre.** Alinear §12 y §15.6 respecto del candidato exacto y del acto de alcance, y rotular R6 e IQA-006 como antecedentes de la revisión. El gate de QA documental competente y el de aceptación deben apuntar al mismo nuevo candidato identificado por hash, cada acto dentro de su alcance. La decisión de alcance, el despacho de QA y la eventual aceptación son actos distinguibles. G-E3 y la matriz de cierre de integración quedan fuera de este defecto.

**Observación LOW.** El rótulo de R6 en el mapa de artefactos y en §15.4, la remisión de §11 a §15.4 para la transición que desarrolla IM-09 y los encabezados §§3–4 repetidos dentro de §15 dificultan localizar la regla aplicable. R7:310, 408, 473, 491, 610–628. Son ajustes editoriales, distintos de la discrepancia de identidad en los gates.

## 6. Regresiones focales y cobertura histórica

Se compararon las 44 filas VN base de R5, R6 y R7. Son idénticas y suman 10 AR, 4 PV, 4 SR, 5 RC, 4 VR, 6 BD, 3 IN y 8 X. Las 18 VN-IM son disjuntas y dan 62 IDs VN únicos en el candidato. Se contaron en los blobs fuente 38 controles de S2 (14 AR-AC, 18 AR-T y 6 AR-N), 12 de S3 (A1–A12) y 8 de S4 (SR-T01–08). Son 58 controles heredados. La cobertura de la presente IQA es el análisis de las nueve reglas, los 18 escenarios y los cruces afectados. Los 102 controles base y heredados se verificaron como inventario, con contrastes focales en las superficies siguientes.

| Cierre / superficie | Resultado del contraste |
|---|---|
| H01 · Autoridad y solicitudes | `VN-AR-02/04/05/06`, `VN-X-01` y S2:25–41. Se preservan la instrucción directa competente, los dominios por cláusula y la distinción entre propuesta y solicitud emitida. La instancia y su registro no conceden ejecución. La nueva restricción al primer uso de un grant específico para B queda registrada como N01, en IMP-07. R7:55–79, 86–97, 123–141, 508, 550, 579–590. |
| H02 · `UNKNOWN/PARTIAL`, readback y canal separado | `VN-AR-08/09`, `VN-X-02/03/08`; S2:111–119, AD:13–18. IM-07 controla la operación exacta. CE-A conserva autoridad y guard independientes para evidencia en superficie disjunta. CE-B devuelve evidencia preparada y conserva STOP. Ante `PARTIAL`, el completado de la misma reserva espera reconciliación y disposición. R7:145–178, 596–602. |
| H03 · Agregación de QA y competencias | `VN-RC-01/02/04`, `VN-X-05`. Designación, informe individual, umbral, acto agregador, estado de índice y aceptación permanecen como actos propios. El texto base de §7 coincide con R5. N02 afecta el enlace de gates al candidato, con independencia de quién puede decidir el cierre. R7:242–274, 418–423, 508, 579–590. |
| H04 · Inventario y distribución | `VN-BD-01..06`, `VN-X-06`. Coinciden el orden y las 14 filas de payload, más el manifiesto previsto. Se preservan restricciones de symlinks, fuente, destino, hashes internos y anclaje externo. La verificación del ZIP de transferencia corresponde al expediente documental. R7:278–333, 628. |
| H05 · Corte, compatibilidad y pin | `VN-VR-01/04`, `VN-X-04`, `VN-IM-18`. El corte conserva identidad, fuente de autoridad, revisiones, incertidumbre y datos históricos. El gate prospectivo de IMP-07 incorpora una obligación de admisibilidad que debe evaluarse en cada flujo. R7:200–223, 397–410, 610–621, 654. |
| M01 · Procedencia y separación de funciones | `VN-PV-01..04`, A1–A4, A9–A12 y `VN-IM-09/10`. Las afirmaciones se atribuyen por predicado, pin y evidencia. Rol, instancia, cuenta, persona y competencia son identificables. Una constancia sirve de fuente directa de su propio contenido y se atribuye como secundaria para un acto ausente. R7:62–66, 188–198, 479–489, 550–552, 645–646. |
| M02 · Custodia y clasificación | `VN-SR-02/03/04`, `VN-X-07` y SR-T02/03/06/07. El descubrimiento de una fuente y la elegibilidad de un destino no habilitan transferir el original. El sobre lleva los límites del efecto y conserva la clasificación y el permiso de bytes/canal. R7:225–236, 512–532, 557–577, 606–608. |
| M03 · Cierre de integración y G-E3 | R7:421–441 y `VN-IN-02` coinciden con R5. V coteja evidencia y su pin. Solo Control o D con competencia expresa puede disponer cierre tras verificar C e informe. P publica el acto con grant propio, guard y readback. Sin D competente, `INTEGRATION_CLOSURE_PENDING`. Con decisión competente y sin P autorizado, `CONTROL_INDEX_PUBLICATION_PENDING`. H→Y antes de aceptación exige QA de Y. H→C después de integración autorizada exige la equivalencia/revalidación que corresponda. R7:375, 421–441, 627. |

Los siete cierres antecedentes H01–H05 y M01–M02 se preservan como historial de R5. El delta conserva sus controles base y G-E3/M03. N01 y N02 identifican problemas en la nueva aplicación de esos controles en R7. El informe no reabre R5 ni traslada un resultado histórico al candidato nuevo. R5:430–448, Q6:132–134, 149–162 y R7:633, 656.

## 7. Compatibilidad, límites y siguiente gate

El protocolo congelado y las plantillas v1.0 ya exigen responsabilidad durable, registro, autoridad aplicable y acuse antes de actuación. La regla candidata agrega una precondición de ID propio, persistencia y readback **antes del primer despacho**, con estado elegible. Un flujo v1.0 puede enrutar un encargo identificado, con autoridad y contrato recuperables, y completar la verificación durable durante el intake antes de cualquier acción material. El orden candidato impediría ese flujo si faltase el readback preenvío. Un adoptante que ya acredita esas condiciones en el mismo momento puede resultar equivalente. La evaluación recae en las obligaciones de cada flujo. La existencia de un migrador no demuestra compatibilidad. Si se confirma una ruptura obligatoria y se adopta la política propuesta, corresponde evaluar MAJOR bajo esa política. La etiqueta y la incorporación de IMP-07 siguen siendo decisiones del Owner. S1:115–129, 185–210, 243–257, S5:7–16 y R7:200–216, 397–410, 610–621.

El caso abstracto de un locator histórico puede conservarse con reconciliación prospectiva y evidencia de continuidad. La verificación del caso particular MO requeriría acceso de lectura a los dos archivos fijados o una copia verificable que acredite ruta, commit y blob. La revisión actual verificó documentos, pines y consistencia de diseño. El soporte real de CAS, el acceso efectivo al destinatario, las pruebas de producto, el histórico G2-B, el estado de permisos y la vigencia de HEAD quedan fuera de esa evidencia.

**Siguiente gate recomendado.** Registrar `DESIGN REVISE` contra el SHA exacto de R7. Solicitar una revisión documental posterior que corrija N01 y alinee la identidad de los gates en N02, con nuevo nombre, SHA y delta. La siguiente re-QA debe contrastar la concesión específica de B disponible/consumida, la designación QA y el encadenamiento despacho–dictamen–aceptación sobre el candidato correcto, con un cotejo focal de F01, F02 y G-E3. Elevar al Owner, por acto separado, la decisión de alcance de IMP-07 y, tras QA suficiente, la aceptación del artefacto exacto que corresponda. Implementación, integración, release y adopción requieren sus propias decisiones.

```text
CANDIDATE_SHA256: 555857648da6389cdc50dd00a82f76c925b16e56695e6da49c52fb3f1f46bc89
IM_RULES_REQUIRED: 9
IM_RULES_REVIEWED: 9/9
IM_RESULT: 8 VERIFIED / 1 PARTIAL
VN_IM_REQUIRED: 18
VN_IM_REVIEWED: 18/18
VN_IM_RESULT: 17 VERIFIED / 1 PARTIAL
VN_R5_INVENTORY_EXPECTED: 44
VN_R5_INVENTORY_VERIFIED: 44
LEGACY_CONTROLS_INVENTORY_EXPECTED: 58
LEGACY_CONTROLS_INVENTORY_VERIFIED: 58
F01_DISPOSITION: CLOSED DESIGN
F02_DISPOSITION: CLOSED DESIGN
F03_DISPOSITION: PARTIAL
PINNED_BOT_MO_SHI_HISTORICAL_EVIDENCE: INCONCLUSIVE
MATERIAL_FINDINGS_OPEN: 2
MATERIAL_FINDING_IDS: N01 (F03 RESIDUAL) / N02 (CANDIDATE GATE IDENTITY)
QA_VERDICT: DESIGN REVISE
```
