# PCM-DEV-003 · Proveniencia del replay

Autor PCM-DEV-001. Clasificación PUBLIC_CLEARED. Verificación local de objetos Git y de campos remitidos o recibidos. TRANSFER_REPLAY.txt conserva las comprobaciones ejecutadas. Los objetos son públicos y se referencian por sus pins. La etiqueta de copia recibida conserva el nivel de atribución disponible.

| Registro | Commit | Blob o ruta |
|---|---|---|
| Encargo de desarrollo T01 | `1dc39b07031dc623fbaba17ac6b3348db672ea8c` | `d7c5aef2af46d714990076e246d9660aca540780` |
| ACK de desarrollo T02 y referencias de su REPORT | `62924aed9283d323adf3139bbf0a4da44dd4c75c` | `f4344613471e4a5c17567bceee56202ae68c47ad`, `PCM-DEV-002/RETURN.md`, `PCM-DEV-002/MANIFEST.sha256` |
| T03 de desarrollo, captura del receptor | `1359c7609c5afd43b6b7b904e6cc1ff14b269a80` | `3b47f1fe7a646190823d31b194238292c117a32e`, 1,774 bytes, SHA-256 `c7c0a54f3cc206464ef3be4d9ab536d95e8bc709d8c27112c486eb795c74e99f`; procedencia `b3af4bcf7390b6337d021da31c3098457c4caa6b` |
| Recibo y encargo QA T01 | `b69aeea5c718135bf2501d9eccd49c624e5f94f3` | `440da4caaca3405d44d3edb314ad20d1d1c203dd`, `76a6db2010dabfed42e47a1ec548c0991b9ec40c` |
| ACK de QA y evidencia de su REPORT | `be41e2d5d219bf7ca4687cf9a65aecda403c7333` | `PCM-DEV-002-IQA-001/ACK.json`, reporte `a5314d1fc441c1391780c4d794619d23d9bdbfce`, manifiesto `3657d95ce66689745992ba5a93a63fb3dae8cad7` |
| T03 de QA íntegro | `39053deab7aa12f46d8aab5d9a5207011316f65f` | `8b2c445700050575c7bce340ddf63b6ec0e5834b`, 2,168 bytes, SHA-256 `962ba9a718a6b2b555587bec678dd342abffff7149b323794af52dbd016d3059` |
| Encargo correctivo T01 | `3fd82c9faafa582317c822a39697b11b941a457b` | `74d6be29d61d0f66f14ac225256ecffc710529de` |
| Copia recibida de T01 y ACK T02 | `b333e00cb578932868a9f086181e4cc887db019b` | `PCM-DEV-003/intake/RECEIVED_T01.json`, `PCM-DEV-003/intake/ACK.json` |

Para reproducir, recuperar los originales anclados, verificar blobs, longitudes y hashes exigidos. Ejecutar el checker sobre los sobres JSON íntegros y las copias recibidas. Proyectar de los encargos documentales sus IDs, tipo, correlación, identidades y revisión de control como fuentes de contraste. Para cada respuesta directa, comparar tipo, correlación, asignación y ambos extremos. Para cada nuevo encargo, comparar el antecedente por ID y las identidades y asignación por su propio despacho. Abrir cada artefacto por el commit indicado y recalcular longitud y SHA-256. Las pruebas en S2 demuestran la secuencia y los casos negativos por separado.
