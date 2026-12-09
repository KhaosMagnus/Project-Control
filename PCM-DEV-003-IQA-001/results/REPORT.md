# PCM-DEV-003-IQA-001 · Re-QA focalizada del bootstrap portable MVP

**Dictamen técnico independiente: PASS sobre D2 para el MVP declarado. PQA-01 CLOSED y PQA-02 CLOSED.** La cadena de transferencia distingue las respuestas directas de los encargos posteriores a otra instancia. La verificación de entrada y el acuse durable preceden a cualquier acción material del encargo. Dos reconstrucciones limpias de S2 produjeron exactamente el ZIP publicado en D2. El dictamen original REVISE permanece ligado a D.

| Objeto | Identidad verificada |
| --- | --- |
| Encargo `PCM-DEV-003-IQA-001-T01` | Control `79b808a43efc706fd1294f10e5de29110e584bb0` · blob `cd056f3a5c261bbb5fd3e767f91d74fbcd327e8f` · 5.157 bytes · SHA-256 `73d40ff15a5c7b1db4505bfc8d25ed06a3bf484a3d982f126db4c99711de2eb5` |
| Autoridad de QA y depósito | PCM-003-AUTHREQ-001 §§5–7, commit `e3c2b7dd26c1ce4959952a52770b6432c9513a84`, blob `16262e86a1c99a2570b1db3807d18270ca7e2519`; PCM-003-AUTHREQ-002, commit `d33be86656b4dc61cf008734d803833238be87f7`, blob `24db19c8240ffc35a4573e765dc045a1f0e6d4ec` |
| ACK de QA `PCM-DEV-003-IQA-001-T02` | `3cd247bf9560b13bfef6c1a1da8b00109b009720` · blob `7aadef98c31c50c4642fe116f1005e8f67dc493b` · SHA-256 `9aba43719ffd5776f73258f9eef0bfe465038aba7e9d727cc230e5448f89e351` |
| D revisado anteriormente | `43ec0c0ea6e3b39b86bbd2c2c3b8799b1d687740` · padre único de S2 |
| S2 · fuente de reconstrucción | `4730706063f4cffbb9c155fd0cfc16c37102c992` · árbol `92adbd0c7bd84b637343a84b9d25d74666e9e0a5` |
| D2 · distribución ensayada | `3c57bde293d4805cd296484a8854541ec49ba477` · árbol `ca8cc9f3f01faec556c04ad270ef60221a709883` · padre único S2 |
| ZIP en D2 | Blob `d6188385ef810a823aaef5d4d6249d813eef75e2` · 80.531 bytes · SHA-256 `906b7107d7c8827d6e400428373c896f97e1d618895c5120b408b3076fffebdb` |
| Sidecar / manifiesto interno | Blob del sidecar `92d379a26b564f3afa9f7cb561f95720a4a85ebd` · SHA-256 del manifiesto interno `93007911f822c517483314e5d5beafad643139782bace6e0ca67c4dd8894a11d` |

PCM-PQA-001 emitió la QA inicial y reevalúa la corrección. Su participación fue de revisión independiente, sin autoría en S2/D2. La cuenta GitHub visible es `KhaosMagnus`, ID `328893145`. La independencia de la persona física queda **NOT_VERIFIED**. El ACK se cotejó por bytes en GitHub a las 07:12:23 UTC el 9 de diciembre de 2026. La ejecución comenzó después de esa lectura, a las 07:12:55 UTC.

| Hallazgo | Disposición | Verificación |
| --- | --- | --- |
| PQA-01 · Correlación | **CLOSED** | Protocolo §7 y plantilla exigen que ACK/REPORT directos conserven asignación e inviertan proyecto, instancia y rol. Una asignación causal enlaza el evento anterior y usa despacho, asignación y autoridad propios. El replay verificó siete respuestas directas y tres enlaces causales, entre ellos REPORT del desarrollador → nueva QA con destinatario PCM-PQA-001. Nueve variantes sintácticamente válidas fueron rechazadas por el contraste semántico independiente. |
| PQA-02 · Acuse previo | **CLOSED** | Protocolo §7, plantilla y guía coinciden en la secuencia verificar → registrar ACK correlacionado → actuar. Se permiten lecturas seguras y recuperación de evidencia. El fixture local registró el marcador de efecto en la secuencia completa, y lo dejó ausente ante ACK faltante, autoridad sin verificar o ACK prematuro. El propio encargo aporta una observación operativa de ACK leído en GitHub antes de las pruebas. |

## Alcance ejecutado

- **Custodia.** D→S2 modifica cuatro rutas: guía, protocolo, plantilla y prueba de transferencia. S2→D2 modifica ZIP y sidecar. Verifiqué los seis blobs y el inventario de cambios. Builder, checker, adaptador y originales v1.0, R1–R8 y ENF preservados. Las nueve entradas del manifiesto de evidencia del autor coincidieron.
- **Reproducibilidad.** Git 2.56.1, CPython 3.12.16, Linux x86_64. Dos worktrees limpios en S2 y dos destinos externos nuevos. Ambos ZIP coinciden por `cmp` entre sí y con D2. Verifiqué dos manifiestos internos y sidecars, los 16 encabezados locales y centrales, CRC y perfil, y 15/15 equivalencias entre payload y blobs de S2. Doce de los 15 payloads conservan bytes del ZIP de D.
- **Regresión.** 19/19 pruebas enfocadas y 57/57 en la suite total: 19 de transferencia, 15 del builder y 23 de ENF histórico. Los 23 casos históricos cuentan como regresión y su cobertura queda fuera de la aceptación funcional del MVP. El checker conserva salida `STRUCTURE_VALID_ONLY`. Los controles de autoridad, orden y correlación entre sobres corresponden al receptor.
- **Usabilidad afectada.** La guía sitúa el ACK antes de configurar o publicar cuando el bootstrap llega por encargo. El resultado anterior de arranque y recuperación se conserva para el adaptador y los registros que permanecen idénticos. Contrasté sus blobs y el fixture anterior, en `be41e2d5d219bf7ca4687cf9a65aecda403c7333` blob `acc476abaf9ae08cc3a3489739d14992a2b21959`. Para esta revisión ejecuté el tramo nuevo de orden y efectos. El fixture completo previo figura como evidencia arrastrada y no volvió a ejecutarse.

## Procedencia del replay y límites

El T03 de desarrollo anterior `PCM-DEV-002-T03` pudo reproducirse por campos. La captura del receptor está en `1359c7609c5afd43b6b7b904e6cc1ff14b269a80`, blob `3b47f1fe7a646190823d31b194238292c117a32e`, 1.774 bytes. Sus campos se contrastaron con encargo, ACK, recibo y dos archivos referenciados por pin, tamaño y SHA-256. Los bytes de la serialización original del emisor siguen sin acreditarse. Verifiqué los REPORT completos de QA anterior y del desarrollador correctivo, sus sidecars, y los despachos y ACK intermedios. La copia recibida de PCM-DEV-003-T01 coincide campo por campo con su despacho tras extraer la URL GitHub del enlace Markdown. En la asignación de esta re-QA se aplicó la misma normalización al mensaje de chat.

Los objetos y hashes se recuperaron desde GitHub mediante locadores inmutables. El Owner solo encaminó el sobre, y la recuperación se completó sin intercambio manual de archivos. El ACK del desarrollador existe en el historial de artefactos previo a su informe. El inicio real de la edición en el historial separado de producto sigue atribuido a su declaración. La prueba independiente de orden cubre este encargo y el fixture focalizado. Fuera de alcance quedan autenticación física, routing automático, entornos distintos del ensayado, concurrencia del conector, adopción externa y despliegue ENF. Continúan diferidos R5 pleno, R8 e IMP-07.

## Perímetro de release y decisión pendiente

Para una versión estable, seleccionar el payload `bootstrap/successor/`, el builder `tools/build_portable.py`, las pruebas `tests/test_build_portable.py` y `tests/test_transfer_contract.py`, más el ZIP y sidecar del pin de distribución aprobado. Conservar las referencias históricas. El delta total entre main y D2 contiene 54 rutas, incluidas planificación y ENF experimental. La versión y el inventario final requieren decisión del Owner. Cualquier cambio de marcador, contenido, empaquetado o identidad resultante de integración requiere fijar los nuevos pins y aplicar la revalidación correspondiente.

`R-MAIN` está activa, con PR, una aprobación, historia lineal y métodos squash/rebase. Sigue pendiente acreditar un revisor GitHub independiente y elegible. La decisión de aceptación, la autorización de integración, la verificación de la ref destino y el SHA resultante quedan en sus gates separados. El PASS corresponde a D2 dentro del MVP examinado.

**Siguiente acción de PCM-003.** Registrar el cierre de PQA-01 y PQA-02 y el PASS exacto de D2/S2. Presentar al Owner el candidato, la versión y el perímetro para decisión y acreditar la ruta de revisión GitHub antes de habilitar la integración.

### Referencias

- [Encargo de re-QA](https://github.com/KhaosMagnus/Project-Control/blob/79b808a43efc706fd1294f10e5de29110e584bb0/handoffs/PCM-DEV-003-IQA-001_PCM-PQA-001_FOCUSED_REQA_2026-12-06.md)
- [Dictamen de D](https://github.com/KhaosMagnus/Project-Control/blob/be41e2d5d219bf7ca4687cf9a65aecda403c7333/PCM-DEV-002-IQA-001/REPORT.md)
- [ACK durable](https://github.com/KhaosMagnus/Project-Control/blob/3cd247bf9560b13bfef6c1a1da8b00109b009720/PCM-DEV-003-IQA-001/ack/ACK_ENVELOPE.json)
- [Recibo del desarrollador](https://github.com/KhaosMagnus/Project-Control/blob/79b808a43efc706fd1294f10e5de29110e584bb0/operations/PCM-DEV-003_RETURN_RECEIPT_2026-12-06.md)
- [R-MAIN](https://github.com/KhaosMagnus/Project-Control/rules/27709862) · [Antecedente P5](https://github.com/KhaosMagnus/Project-Control/blob/79b808a43efc706fd1294f10e5de29110e584bb0/records/g2b/PCM-001_G2-B_P5_SECOND_INSTANCE_REVIEW_DISPOSITION_2026-11-20.md)
