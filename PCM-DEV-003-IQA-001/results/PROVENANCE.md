# PCM-DEV-003-IQA-001 · Procedencia del expediente

Clasificación **PUBLIC_CLEARED**. PCM-PQA-001, INDEPENDENT_PORTABLE_QA. Captura 9 de diciembre de 2026, 01:12–01:16, Ciudad de México. Identidades y pins de un repositorio público, logs revisados e insumos sintéticos. Producción independiente en Linux x86_64 con Git 2.56.1 y CPython 3.12.16. El manifiesto excluye su propia huella.

| Evidencia | Método |
| --- | --- |
| REPORT.md | Dictamen exacto de D2 y S2 sobre el encargo verificado en `79b808a43efc706fd1294f10e5de29110e584bb0`. |
| CUSTODY.txt y PAYLOAD.tsv | `git rev-list --parents`, `rev-parse`, `diff --name-status`, `ls-tree` y `git show` sobre objetos nativos del clon. Comparación por bytes de ZIP y miembros, análisis de encabezados locales y centrales con Python `struct` y `zipfile`, CRC con `testzip`, SHA-256 con `hashlib`. |
| REBUILD.txt | Dos `git worktree add --detach DESTINO S2`. `python3 tools/build_portable.py --repo . --revision S2 --output NUEVO_DESTINO_ABSOLUTO` en cada worktree. `cmp` contra ZIP recuperado con `git show D2:ruta`, comparación entre ambos builds y `sha256sum -c` para sidecars y manifiestos extraídos. |
| TARGETED_TESTS.txt y TEST_SUITE.txt | En S2, después de leer el ACK de GitHub. `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -p test_transfer_contract.py -v` y `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v`. |
| CLEAN_READBACK.txt | Inspección de `git rev-parse HEAD` y `git status --porcelain=v1 --untracked-files=all` en los dos worktrees al terminar. |
| TRANSFER_REPLAY.txt | Verificación de object IDs y huellas desde Git, lectura de grants y ancestry por `merge-base --is-ancestor`. Ejecución del checker extraído de D2 por cada sobre JSON y cada mutación de control. Receptor independiente en Python cotejó despacho, correlación, autoridad documentada y punteros de evidencia. |

El replay proyecta solo los campos explícitos del encargo Markdown histórico para contrastar las relaciones. La captura histórica preserva su procedencia como copia de receptor. El desconocimiento de su serialización original sigue documentado. La normalización de enlaces Markdown se realizó en memoria para resolver las URLs; los blobs de despacho y recepción se preservaron íntegros.

Las variantes negativas cambiaron individualmente proyecto, instancia y rol en cada extremo, además de assignment_id, reply_to e inversión indebida de un encargo causal. El fixture de orden usó una carpeta diferente por caso. Durante la secuencia válida, el fixture grabó y leyó el ACK correlacionado antes de escribir un marcador local de efecto. Los negativos omitieron el ACK, omitieron la verificación o adelantaron el ACK. En todos ellos el marcador quedó ausente y las lecturas continuaron. Es una comprobación de procedimiento con entradas y efecto sintéticos.

El orden observado del encargo real se acredita mediante el ACK en `3cd247bf9560b13bfef6c1a1da8b00109b009720`, su lectura de retorno a las 07:12:23 UTC y el comienzo de las pruebas a las 07:12:55 UTC. Los resultados y el sobre REPORT se depositan por separado para que el sobre enlace la revisión real de evidencia.
