# PCM-DEV-003 · Retorno de corrección focalizada

**Publicado para re-QA independiente.** PCM-DEV-001 devuelve a PCM-003 las correcciones de PQA-01 y PQA-02 bajo PCM-003-AUTHREQ-002. El dictamen REVISE del candidato anterior conserva su alcance histórico.

| Identidad | Revisión o digest |
|---|---|
| Encargo | PCM-DEV-003-T01, control `3fd82c9faafa582317c822a39697b11b941a457b`, blob `74d6be29d61d0f66f14ac225256ecffc710529de` |
| Grant | `d33be86656b4dc61cf008734d803833238be87f7`, blob `24db19c8240ffc35a4573e765dc045a1f0e6d4ec` |
| ACK T02 | `b333e00cb578932868a9f086181e4cc887db019b`, `PCM-DEV-003/intake/ACK.json`, depositado y releído antes de editar |
| Base D | `43ec0c0ea6e3b39b86bbd2c2c3b8799b1d687740` |
| Fuente S2 | `4730706063f4cffbb9c155fd0cfc16c37102c992`, único padre D, árbol `92adbd0c7bd84b637343a84b9d25d74666e9e0a5` |
| Distribución D2 | `3c57bde293d4805cd296484a8854541ec49ba477`, único padre S2, árbol `ca8cc9f3f01faec556c04ad270ef60221a709883` |
| Protocolo | Blob `f6e07d669e66145f50874d322931c11f0e20b735`, SHA-256 `6a8a99b3b646c979c8a373bfcd8a3de2cf82c638de3c75ea0426831ede598c96` |
| ZIP | Blob `d6188385ef810a823aaef5d4d6249d813eef75e2`, 80,531 bytes, SHA-256 `906b7107d7c8827d6e400428373c896f97e1d618895c5120b408b3076fffebdb` |
| Sidecar | Blob `92d379a26b564f3afa9f7cb561f95720a4a85ebd`, 110 bytes |
| Manifiesto dentro del ZIP | SHA-256 `93007911f822c517483314e5d5beafad643139782bace6e0ca67c4dd8894a11d` |

## Cambios y resultados

- **PQA-01.** El protocolo §7 y la plantilla distinguen la respuesta directa de la continuación causal. ACK y REPORT conservan la asignación e invierten los identificadores completos. Un nuevo ASSIGNMENT usa su propia orden, autoridad, asignación y destinatario. Los ejemplos y las pruebas cubren ambos tipos de respuesta, un nuevo destino QA y rechazos semánticos que pasan el chequeo estructural.
- **PQA-02.** El protocolo, la plantilla y START_HERE exigen verificar el encargo y los refs vigentes, registrar el ACK correlacionado y luego ejecutar. Los fixtures cubren el ACK ausente o prematuro y la orden válida. Las lecturas seguras y la recuperación de evidencias pueden continuar cuando el efecto está bloqueado.
- **Replay.** Se verificaron los campos recuperados del T03 de desarrollo contra su encargo, ACK, recibo de control y 2/2 artefactos. Se contrastó el salto al encargo de QA, el ACK y el T03 de QA íntegro, con 2/2 artefactos. Se contrastó el encargo nuevo contra el T03 de QA, el despacho exacto y el ACK ya depositado, con 1/1 artefacto. Los registros históricos se fijaron por commit y blob como se detalla en REPLAY_PROVENANCE.md.
- **Construcción.** Dos invocaciones independientes desde worktrees limpios de S2 con Python 3.12.16 y Git 2.56.1 en Linux produjeron ZIP y sidecar idénticos. Se cotejaron los 15 insumos byte a byte con Git, los 16 miembros, el inventario anterior, metadatos, CRC y manifiestos. Se conserva el marcador dev-candidate. Solo cambian la guía, protocolo, plantilla y manifiesto dentro del ZIP.
- **Pruebas.** 19/19 pruebas focalizadas y 57/57 en la suite completa. La suite contiene 19 de transferencia, 15 de builder y 23 de integridad ENF histórica. La ejecución fue local. GitHub no mostró una corrida de CI para el push de D2 al consultar.

CHANGED_PATHS.txt lista seis rutas, con modos y blobs antes y después. S2 cambia tres documentos del paquete y la prueba de transferencia. D2 actualiza exclusivamente el ZIP y su sidecar. El checker y el builder conservan sus blobs. La publicación de D2 fue no forzada con D como HEAD esperado. Se verificaron padres, árboles, rutas y bytes. La lectura posterior confirmó dev/portable en D2, main en `6d6f3639bc0cb84bc76845ad66f859e3fa1117bb` y meta/project-control en `3fd82c9faafa582317c822a39697b11b941a457b`.

## Límites y retorno

El T03 de desarrollo es una captura del receptor. El replay verifica campos y referencias. La identidad byte a byte del envío original, su autenticación y el momento histórico de su ACK no se deducen de la captura. El checker conserva STRUCTURE_VALID_ONLY. La revisión semántica empleó los registros fijados y fixtures explícitos. Quedan fuera la automatización de la puerta, el routing automático, las carreras del conector, la prueba multiplataforma y la adopción real. El alcance diferido de R5, R8, IMP-07 y ENF continúa según el candidato previo.

PCM-003 debe registrar este retorno y encargar a PCM-PQA-001 re-QA focalizada sobre D2, con S2 para reconstrucción. La decisión del Owner sigue siendo necesaria para aceptación e integración.
