# PCM-REL-001-IQA-001 · Revalidación independiente de Bootstrap v2.0.0

**PASS técnico para el candidato exacto RD.** El perímetro autorizado es reproducible y conserva la semántica del MVP aceptado en D2. No se observaron hallazgos materiales en las verificaciones encargadas. El acto A de AUTHREQ-003 acepta D2, B autoriza la preparación de v2.0.0 y C mantiene en HOLD los permisos y protecciones y reserva integración y release. La aceptación de RD corresponde al Owner.

| Objeto | Identidad verificada |
| --- | --- |
| Encargo T01 | Control `4f8d4018c45bab8bc5455f4d15a7ccd63021841e`, blob `dc3496444d710fdbdef3ee6ed50bd769bf0260f7`, 5.305 bytes, SHA-256 `acbd41d9cb728aea44403c1b14bc69eed1527f9747d7d634cdc29700b9c6c58e` |
| Autoridad | AUTHREQ-003 A ACCEPT/B GRANTED/C HOLD en `5541c5fb7958f6803c4a535a35a4c0470992c4cc`, blob `77f25402fd65c2ff859ce9d2666a577887d63bc3`. AUTHREQ-001 §§5–7 y AUTHREQ-002 para delegación y depósito público |
| ACK T02 | `235d8f2896a122a92663fb7f0c2e3eb73d18d4c6`, blob `bd4301dac8f5eedcfa9af11d05317e8537a69598`, SHA-256 `ff766a7851abb94efde6692f9432e2703d9eb73e50137b7ee74d6d3adab723c8` |
| Base main | `6d6f3639bc0cb84bc76845ad66f859e3fa1117bb` |
| RS · fuente | `ff32d1bde7627885759cf907ede753dbbafcf00b`, árbol `9d2276a107b7b95bd6b983d21b8e109f0936ddaf`, padre único main |
| RD · candidato | `50d388d978cdf281154afe46add597196e29a1ca`, árbol `dc0de2a1d34ca42a9151875cd479823874e21c54`, padre único RS |
| Referencia aceptada D2/S2 | D2 `3c57bde293d4805cd296484a8854541ec49ba477`, S2 `4730706063f4cffbb9c155fd0cfc16c37102c992`. QA previa `c54610873e3ef993b1d023149403d75c79ef727d`, blob `aa3cd2a50856c5b9f9a77da7b623ae846b79deff` |
| ZIP | `bootstrap/dist/successor/PROJECT_CONTROL_BOOTSTRAP-v2.0.0.zip`, blob `cea56e75e1815cfcc7046fc82b1012c280a8588e`, 81.742 bytes, SHA-256 `3d40eeb3564e801224a4d414c06f88aa223f5143cb291c611ee82bdc8fe8a333` |
| Integridad de distribución | Sidecar blob `b99e82faa17e7c4e3b90f6cd385588276c8a331f`, manifiesto interno SHA-256 `6e9d74aef52aa139443fb3bbe7938e024efa6b12a4b496d14ce29e426c0813b4` |
| Protocolo del payload | Blob `35f19507c91bc00cccffcbf1bea8a7221f252d51`, SHA-256 `6cff2dd9c835faa209eadc05b4b847315cb4a324456830db90aa9fbd3f9538c8` |

PCM-PQA-001 emitió la revisión anterior de D2 y participó en RS/RD exclusivamente como revisor. Sesión GitHub visible `KhaosMagnus` (328893145). La independencia física sigue **NOT_VERIFIED**. El ACK se cotejó por bytes desde GitHub a las 08:37:38 UTC, antes del inicio de ejecución a las 08:37:57 UTC el 9 de diciembre de 2026.

## Criterios comprobados

| Área | Resultado y prueba |
| --- | --- |
| Custodia y perímetro | **PASS.** RS tiene 19 rutas, RD 21, todas blobs regulares 100644. Verifiqué las 20 referencias D2 del perímetro congelado y las 21 filas de FINAL_INVENTORY con objetos Git. RS selecciona 18 rutas de fuente, herramientas y pruebas de D2, más README. Diez de las 18 coinciden por bytes y ocho contienen cambios de versión, documentación, presentación o pruebas. RD añade el ZIP y su sidecar renombrados. El árbol excluye planificación, ENF experimental, distribuciones históricas y archivos dev-only. Verifiqué 11/11 entradas de evidencia del autor y el REPORT íntegro con sidecar y punteros inmutables. |
| Equivalencia funcional | **PASS.** Los términos normativos y §§1–16 son idénticos por bytes, incluido §7. En §0 y §17 se revisaron cambios de identificación, descripción del estado y enlaces, con los controles de autoridad y publicación separados conservados. Template, checker, adaptador y pruebas de transferencia son idénticos a D2. PQA-01 y PQA-02 conservan su cierre. El builder solo cambia docstring y raíz/nombres derivados de salida. La prueba del builder añade tres aserciones de nombre. La guía conserva la secuencia de ACK y la migración conserva mapeo, cutover manual y tratamiento de UNKNOWN. Las referencias inmutables del protocolo y paquete v1.0 y del diseño R5, así como los enlaces relativos, resolvieron en objetos de GitHub. |
| Reconstrucción y pruebas | **PASS.** Git 2.56.1, CPython 3.12.16, Linux x86_64. Dos worktrees limpios y exactos de RS en destinos externos distintos. `cmp` confirmó coincidencia de ambos ZIP y del binario publicado en RD. Verifiqué 15/15 equivalencias de miembro a blob de RS, 16 entradas, raíz v2.0.0, CRC, atributos locales y centrales, orden, timestamps, manifiesto interno y sidecars. La suite pasó 34/34 en RS y 34/34 en RD, con repositorios de prueba limpios al final. Los 23 casos históricos ENF están fuera del árbol aprobado y de la cobertura requerida para el MVP. |
| Uso práctico | **PASS local sintético.** Sobre el ZIP extraído y pin del checkout proyectado ejecuté bootstrap con Git bare inicialmente vacío, decisión del Owner del fixture, asignación y ACK durable. Antes del ACK el guard mantuvo ausente la rama de gobierno y permitió lectura segura. Después del ACK completé y publiqué cuatro registros iniciales, decisión y protocolo exacto. Una actualización guardada ganó y un commit distinto con expectativa obsoleta recibió `stale info`; el destino de producto siguió ausente. Un lector independiente recuperó revisión viva, rol, autoridad, ACK, pin y digest de protocolo, retorno con hash y siguiente ruta. |

## Estado del payload y decisiones externas

La etiqueta interna `VERSIONED_CANDIDATE_PENDING_INDEPENDENT_QA_NOT_ADOPTED` describe el estado de preparación fijado en RS/RD. El protocolo admite que decisiones posteriores se registren por separado, con su propio estado, autoridad y revisión, y preserva la fuente histórica. La inspección de §§3, 6, 8, 14, 16 y 17, de la política de versiones y del uso por pin en el fixture respalda conservar intactos el protocolo, manifiesto y ZIP. Un registro externo de aceptación, integración o release puede establecer el estado vigente si referencia RD/RS, SHA-256 del ZIP, huella del protocolo y su decisión precedente, además del SHA y árbol resultantes cuando correspondan. El canal de distribución debe presentar ese registro vigente junto al archivo. El ZIP aislado conserva su etiqueta de candidato. Una decisión futura que exija cambiar esa etiqueta dentro del ZIP produciría otros bytes y exigiría fijar y revalidar un nuevo pin. No se detectó conflicto material para la ruta de registros externos.

## Recomendación de integración y límites

Presentar al Owner el exacto RD para aceptación. Mantener el perímetro de 21 rutas y preparar el futuro PR protegido con base verificada `6d6f3639bc0cb84bc76845ad66f859e3fa1117bb` y árbol esperado `dc0de2a1d34ca42a9151875cd479823874e21c54` si se promueve el árbol revisado. `R-MAIN` activa exige PR, una aprobación, historia lineal y squash o rebase. La elegibilidad de un revisor GitHub independiente sigue sin acreditarse. Una futura autorización debe fijar PR, destino, base vigente, método, verificación de equivalencia, revisión y tratamiento de cambios concurrentes. Tras la operación, leer el SHA resultante y comprobar contra el árbol esperado el inventario, blobs, modos, ZIP y, según el contrato aplicable, la revalidación del nuevo SHA.

La ejecución cubre Linux y Git local, con autoridad sintética, sin adopción real ni prueba de elegibilidad, autenticación física, concurrencia del conector, otros sistemas operativos ni borrado o cambios de refs protegidas. El checker acredita estructura y el fixture verificó la semántica por separado. La ruta de estados externos se evaluó documentalmente y con un pin de adopción sintética; la aceptación, integración y publicación reales siguen reservadas. El alcance diferido de las mejoras anteriores permanece fuera del MVP.

**Siguiente acción de PCM-003.** Registrar PASS de RD, presentar ese pin al Owner para aceptación y acreditar el revisor antes de solicitar por separado la apertura del PR, su integración y la release.

### Referencias

- [Encargo exacto](https://github.com/KhaosMagnus/Project-Control/blob/4f8d4018c45bab8bc5455f4d15a7ccd63021841e/handoffs/PCM-REL-001-IQA-001_PCM-PQA-001_VERSIONED_CANDIDATE_QA_2026-12-09.md)
- [Decisión Owner](https://github.com/KhaosMagnus/Project-Control/blob/5541c5fb7958f6803c4a535a35a4c0470992c4cc/decisions/PCM-003-AUTHREQ-003_OWNER_GRANT_2026-12-09.md)
- [Perímetro autorizado por el acto B](https://github.com/KhaosMagnus/Project-Control/blob/968c7473b352bac3dad8344974df8e03a86d9834/proposals/PCM-003-AUTHREQ-003_MVP_ACCEPTANCE_AND_RELEASE_PREPARATION_2026-12-09.md)
- [ACK durable](https://github.com/KhaosMagnus/Project-Control/blob/235d8f2896a122a92663fb7f0c2e3eb73d18d4c6/PCM-REL-001-IQA-001/ack/ACK_ENVELOPE.json)
- [R-MAIN](https://github.com/KhaosMagnus/Project-Control/rules/27709862) · [Antecedente P5](https://github.com/KhaosMagnus/Project-Control/blob/4f8d4018c45bab8bc5455f4d15a7ccd63021841e/records/g2b/PCM-001_G2-B_P5_SECOND_INSTANCE_REVIEW_DISPOSITION_2026-11-20.md)
