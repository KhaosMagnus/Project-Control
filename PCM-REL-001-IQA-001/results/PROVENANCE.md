# PCM-REL-001-IQA-001 · Procedencia y reproducción

**PUBLIC_CLEARED.** Expediente de PCM-PQA-001. Observación el 9 de diciembre de 2026, desde las 02:37 de Ciudad de México. Herramientas Git 2.56.1, CPython 3.12.16 y Linux x86_64. Artefactos del repositorio público y valores sintéticos del fixture. El manifiesto excluye su propia huella.

| Archivo | Método |
| --- | --- |
| REPORT.md | Dictamen independiente contra el encargo fijado. |
| CUSTODY.txt / INVENTORY.tsv / PAYLOAD.tsv | Verificación con `git rev-list --parents -1`, `git rev-parse`, `git ls-tree -rl`, `git show`, `git diff`, SHA-256 en Python y comprobaciones de ZIP por `zipfile` y `struct`. Se compararon bytes y modos con los objetos fuente y anteriores. Las comparaciones con la evidencia del autor fueron posteriores a la construcción del inventario desde Git. |
| REBUILD.txt | Dos `git worktree add --detach DESTINO RS` y `python3 tools/build_portable.py --repo . --revision RS --output DESTINO_ABSOLUTO_NUEVO` en cada uno. `cmp` contra el ZIP recuperado con `git show RD:ruta_del_ZIP`, y `sha256sum -c` del sidecar y del manifiesto de cada extracción. |
| rs-a-TEST_SUITE.txt / rd-TEST_SUITE.txt | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v` en clones de trabajo exactos y limpios de RS y RD. `git status --porcelain=v1 --untracked-files=all` verificó limpieza antes y después. |
| FIXTURE.txt | Fixture local con repositorio bare inicialmente vacío y dos checkouts independientes. Los pins Git de fixture solo identifican objetos sintéticos locales. |

El setup del fixture constituye el almacén inicial de autoridad y despacho de un Owner sintético previo al encargo. En la ruta gobernada se leyeron el grant, la asignación exacta y el paquete versionado. Se probó que la ausencia de ACK bloquea la creación de la rama de gobierno mientras permite recuperar el grant. El ACK se registró y se leyó por SHA antes de crear los registros de PROJECT_STATE, ROLE_REGISTRY, INSTANCE_REGISTRY y REQUEST_LEDGER a partir de las plantillas extraídas. La adopción sintética fijó RD, SHA-256 del ZIP y del protocolo, sin modificar el archivo.

La publicación local utilizó `git push --force-with-lease=REF:EXPECTED origin CANDIDATE:REF` sobre una sola ref. Para la creación, la expectativa se fijó en ausencia. Para cada actualización se comprobó antes `git merge-base --is-ancestor EXPECTED CANDIDATE`. Tras un avance válido, un segundo commit diferente, hijo del HEAD antiguo, recibió `stale info`. Se releyeron las refs y la evidencia, y el lector fresco recuperó todo desde un clon lógico vacío con acceso a la URL Git local. El checker extraído produjo STRUCTURE_VALID_ONLY para ASSIGNMENT, ACK y REPORT. La relación de extremos y bytes de evidencia se verificó con Git y SHA-256 fuera del checker.

El ACK real de revalidación fue depositado en `235d8f2896a122a92663fb7f0c2e3eb73d18d4c6` y cotejado desde GitHub a las 08:37:38 UTC. La corrida de reconstrucción se inició a las 08:37:57 UTC. El primer arranque del harness del fixture se detuvo antes de inicializar Git por una búsqueda de texto sensible a mayúsculas. Se corrigió el arnés de lectura y se repitió en un directorio nuevo. El código del candidato y los pins quedaron intactos.
