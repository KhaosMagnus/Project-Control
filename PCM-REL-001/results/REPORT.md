# PCM-REL-001 · Preparación de Project Control Bootstrap v2.0.0

**Candidato versionado publicado para QA independiente.** PCM-DEV-001 devuelve a PCM-003 el perímetro autorizado de 21 rutas sobre la génesis de main. La aceptación A de AUTHREQ-003 corresponde al D2 anterior. La disposición B autoriza la preparación de 2.0.0 y C mantiene pendiente el acceso del revisor y las decisiones de integración y release.

| Objeto | Identidad verificada |
|---|---|
| Encargo T01 | Control `a22ec8451cb75cc180e60f178a0f5e5f73a2a5da`, blob `4192d938ada44eeb0e37b2fc3d860895f55878f5`, 4,109 bytes, SHA-256 `6239aa5d8fbdbb20406d97d48b9af3469a343b8733dc5833096d2798515e9d8e` |
| Decisión A/B/C | `5541c5fb7958f6803c4a535a35a4c0470992c4cc`, blob `77f25402fd65c2ff859ce9d2666a577887d63bc3` |
| Perímetro concedido | `968c7473b352bac3dad8344974df8e03a86d9834`, blob `07aa14d86bd4ce9f760595c5fa8fa274d535ea9f` |
| ACK durable | `52369d034dadc0083bc75aca2ea4328fe6732792`, `PCM-REL-001/intake/ACK.json`, depósito y lectura verificados antes de editar |
| D2 aceptado / S2 | `3c57bde293d4805cd296484a8854541ec49ba477` / `4730706063f4cffbb9c155fd0cfc16c37102c992` |
| Informe de QA de D2 | `c54610873e3ef993b1d023149403d75c79ef727d`, blob `aa3cd2a50856c5b9f9a77da7b623ae846b79deff` |
| RS | `ff32d1bde7627885759cf907ede753dbbafcf00b`, único padre `6d6f3639bc0cb84bc76845ad66f859e3fa1117bb`, árbol `9d2276a107b7b95bd6b983d21b8e109f0936ddaf` |
| RD | `50d388d978cdf281154afe46add597196e29a1ca`, único padre RS, árbol `dc0de2a1d34ca42a9151875cd479823874e21c54` |
| ZIP 2.0.0 | Blob `cea56e75e1815cfcc7046fc82b1012c280a8588e`, 81,742 bytes, SHA-256 `3d40eeb3564e801224a4d414c06f88aa223f5143cb291c611ee82bdc8fe8a333` |
| Sidecar | Blob `b99e82faa17e7c4e3b90f6cd385588276c8a331f`, 103 bytes |
| Manifiesto interno | SHA-256 `6e9d74aef52aa139443fb3bbe7938e024efa6b12a4b496d14ce29e426c0813b4` |
| Protocolo 2.0.0 | Blob `35f19507c91bc00cccffcbf1bea8a7221f252d51`, SHA-256 `6cff2dd9c835faa209eadc05b4b847315cb4a324456830db90aa9fbd3f9538c8` |

## Proyección y cambios

RS contiene README y las 18 rutas seleccionadas de D2. Diez conservan los blobs de D2, incluidas las siete plantillas de gobierno, el checker, el adaptador y las pruebas de transferencia. Ocho adaptan versión, estado o documentación (seis documentos), el identificador de salida del builder y las tres aserciones de nombre en la prueba existente. README se actualizó desde génesis. Se verificaron los bytes de las convenciones del protocolo y sus §§1–16, las reglas de §17, el checker y la prueba de transferencia contra D2. El builder solo cambia dos literales de identidad. VERSION_DIFF.patch muestra el delta de preparación para las nueve rutas modificadas. Los enlaces de v1.0 y R5 apuntan a commits y blobs accesibles por sus pins.

RD añade exclusivamente `PROJECT_CONTROL_BOOTSTRAP-v2.0.0.zip` y su `.sha256` bajo `bootstrap/dist/successor/`. El par `dev-candidate` permanece en D2, con contenido nuevo bajo nombres nuevos en RD. FINAL_INVENTORY.tsv fija las 21 rutas con modo, blob, bytes, SHA-256, ruta previa, blob previo y disposición. Los artefactos experimentales y el historial de diseño se mantienen fuera del árbol de RD.

## Ejecución y lectura

- **Construcción.** Dos worktrees limpios de RS, dos destinos nuevos fuera del checkout, Python 3.12.16 y Git 2.56.1 en Linux. ZIP y sidecar coincidieron con cmp. Se cotejaron los bytes de las 15 entradas contra Git, 16 miembros, metadatos locales y centrales, CRC, manifiesto y sidecar.
- **Pruebas.** 34/34 en RS y 34/34 en un checkout limpio de RD. Cada suite contiene 19 instancias de transferencia y 15 de builder. ENF histórico queda fuera del conjunto.
- **Fixture Git.** Se partió de un almacén bare vacío. Un ACK correlacionado se depositó antes de inicializar gobierno. El fixture de secuencia bloqueó efecto con ACK ausente. El caso de expectativa obsoleta intentó publicar un commit distinto y preservó el HEAD existente. Un lector nuevo recuperó protocolo, estado, roles, instancia, ledger y el artefacto de retorno por revisión exacta. El checker del ZIP extraído registró STRUCTURE_VALID_ONLY.
- **Publicación.** Actualización no forzada de `release/bootstrap-v2.0.0` desde HEAD esperado `6d6f3639bc0cb84bc76845ad66f859e3fa1117bb`. Se verificaron padres, árboles, rutas, blobs y binarios exactos. La lectura posterior confirmó RD como HEAD de la rama y que main, dev/portable y meta/project-control conservan los pins de entrada.

## Límites y siguiente ruta

La verificación es de autoría. La ejecución fue local y el fixture fue sintético. Identidad física, despliegue real, concurrencia del conector, automatización de autoridad y otras plataformas quedan fuera de la evidencia. El alcance diferido de R5, R8, IMP-07 y ENF se mantiene.

PCM-003 registra el retorno y encarga a PCM-PQA-001 revalidar RD y reproducir el ZIP desde RS. La aceptación de RD, la elegibilidad de revisión en GitHub, una integración por PR y un release requieren sus propias decisiones.
