# PCM-DEV-002-IQA-001 · Procedencia y método

Expediente público del encargo independiente. Clasificación de todos los archivos de este directorio **PUBLIC_CLEARED**. Incluye identidades públicas del repositorio, logs técnicos revisados y valores sintéticos. Captura en la ventana 2026-12-06 01:26–01:35 UTC, 2026-12-05 hora local de México. Ejecución independiente con Git 2.56.1, CPython 3.12.16, Linux x86_64 y Git file transport para el fixture. El manifiesto excluye su propia huella. Resolución de revisiones y blobs desde GitHub, con objetos nativos de un clon para los contrastes locales.

| Archivo | Fuente y método |
| --- | --- |
| REPORT.md | Dictamen de PCM-PQA-001 sobre D y S exactos, con los alcances y límites del encargo vigente. |
| ACK.json | Registro del acuse emitido al recibir la asignación T01; validación con el checker extraído. |
| CUSTODY.txt | Comprobaciones independientes de parentesco, árboles, alcance, pins, evidencias del autor y archivo ZIP, a través de Git, hashlib, struct y zipfile. Obtención del ZIP publicado con `git show D:bootstrap/dist/successor/PROJECT_CONTROL_BOOTSTRAP-dev-candidate.zip`. |
| PAYLOAD.tsv | Inventario y digest por miembro generados cotejando el ZIP publicado con `git ls-tree S` y `git show S:ruta`. La descripción de R5 aportó las 14 rutas documentales; la entrada adicional se confrontó con la declaración del MVP. |
| REBUILD.txt | Dos `git worktree add --detach DESTINO S`. En cada uno, `python3 tools/build_portable.py --repo . --revision S --output RUTA_ABSOLUTA_NUEVA`, `cmp` contra el ZIP leído en D y `sha256sum -c` del sidecar y del manifiesto. Los destinos fueron nuevos y externos a cada checkout. El primer intento de comando con `../build-a` se rechazó por traversal; se corrigió el argumento antes de ejecutar ambos builds definitivos. |
| TEST_SUITE.txt | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v` en el segundo worktree exacto S. Incluye pruebas históricas de ENF como regresión de unidad. |
| CLEAN_READBACK.txt | `git rev-parse HEAD` y `git status --porcelain=v1 --untracked-files=all` por worktree tras ejecución. |
| FIXTURE_AND_TRANSFER.txt | Resultado de fixture QA separado con Git real y esquema/plantillas del ZIP. Los valores de la autoridad son de prueba, y el preflight operativo real se verificó aparte. |

## Fixture Git independiente

1. Inicialicé un repositorio bare y un escritor nuevos. `git ls-remote origin 'refs/heads/*'` devolvió un inventario vacío. Elegí proyecto ASTER-FIXTURE y refs `stewardship`, `delivery` e `intake`. El grant de prueba SYN-ADOPT-01 nombró a SYN-OWNER, operador SYN-BOOT-01, rutas, límite de evidencia sintética y reserva de todo efecto de producto. Fixture local y credenciales sintéticas.
2. Completé PROJECT_STATE, ROLE_REGISTRY, INSTANCE_REGISTRY y REQUEST_LEDGER desde las plantillas extraídas. Guardé protocolo exacto, decisión y ruta de recuperación. Publiqué el primer commit de adopción usando `git push --force-with-lease=refs/heads/stewardship: origin R1:refs/heads/stewardship` y comprobé head/bytes por Git. La contraparte de producto permaneció ausente; el registro indica NOT ESTABLISHED y RUN HISTORY NONE.
3. Completé el retorno desde BOOTSTRAP_RETURN, con R1 como adopción. Creé un árbol independiente para evidencia, con retorno y manifiesto bajo SYN-ADOPT-01, y publiqué la rama de intercambio desde ausencia usando el mismo guard, limitado a esa ref. Volví a leer los bytes exactos.
4. Añadí a R2 la ruta al retorno. Verifiqué ascendencia por `git merge-base --is-ancestor R1 R2` antes de `git push --force-with-lease=refs/heads/stewardship:R1 origin R2:refs/heads/stewardship`. Un commit sintético alterno descendiente directo de R1, con la expectativa aún en R1, recibió `stale info`. Verifiqué R2, evidencia y producto ausente.
5. Inicialicé un directorio lector separado, partiendo solo de la URL Git local y el mapa de refs. Resolví HEAD mediante `git ls-remote` y leí por IDs exactos. Recuperé rol, instancia, grant, estado del producto, protocolo, hash de evidencia y siguiente ruta propuesta.
6. Ejecuté el checker extraído en ASSIGNMENT, ACK, REPORT e IMPROVEMENT. El lector resolvió roles, vínculo, autoridad conocida del fixture, tamaño y SHA-256. Ensayé los negativos registrando contraparte estructural y veredicto semántico. Registré la mejora como ACKNOWLEDGED en R3 y verifiqué los originales en depósito y la reserva de producto. Los SHAs del fixture identifican objetos locales de prueba; los trazos depositados distinguen las revisiones públicas de origen.
