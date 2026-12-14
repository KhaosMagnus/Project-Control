# PCM-REL-002 · Producto autocontenido y rutas de entrada

**Sucesor publicado para QA independiente.** PCM-DEV-001 devuelve a PCM-003 la corrección autorizada por PCM-003-AUTHREQ-005. La aceptación histórica de D2 y el PASS técnico histórico de RD conservan sus identidades. La aceptación del sucesor requiere revisión independiente y auditoría del Owner.

| Objeto | Identidad |
|---|---|
| Autoridad y control | `5e805f4e6a829d7a73d3409a92979cc656d578be`, grant blob `31940cbd0323cbcbae2a25fd859f3485b80dafac`, encargo blob `9cbd322d4bebe5b9fa702d921fcbba376a9314b3` |
| Alcance y dirección | `d178b2a20ea2f5b2bd57da862164f8087dc94e2a`, blobs `15bd813d327e470ee81f21ed0c6a44555ff114c8` y `eb0b9c6475228a17e276ab636574bab1ca7267cb` |
| ACK previo y copia recibida | `e715270a17557cb94230890280005e4ba76e707a` bajo `PCM-REL-002/intake/` |
| Base y único padre RD | `50d388d978cdf281154afe46add597196e29a1ca`, árbol `dc0de2a1d34ca42a9151875cd479823874e21c54` |
| Sucesor | `32b3ea0d2752c34b06df84f384b7028d0294b2e6`, árbol `71e68141eee1077514a43fd9ab9ee231dce59cb3`, rama `release/bootstrap-v2.0.0` |
| Manifiesto interno | Blob `655b2ab3ae4f1dc7b78f92837a118a226270f81a`, SHA-256 `4ca78f48e8b5c72f263ac61647690dba3a030e7461b0d64498cfc6595b13dc26` |
| Protocolo | Blob `c798b860205fd777d0b875bb84527e1ac90e0ae9`, SHA-256 `57d6f4c2f3afaac4d40248bebd9218f623244a268a236f8242ee31062ce7cc65` |
| D2 aceptado | `3c57bde293d4805cd296484a8854541ec49ba477`, conserva su identidad y ref |

## D01–D08

| Dirección | Corrección y contraste |
|---|---|
| D01 | Un producto modular de 17 archivos regulares. El manifiesto abarca los 15 insumos y el árbol abarca también README y el manifiesto. Inventario y 41 enlaces relativos verificados. |
| D02 | Salen solamente el ZIP histórico, su sidecar, el builder y dos archivos de pruebas. El sucesor se identifica por commit, árbol y bytes de archivos. Se compararon byte por byte los 17 archivos de cada entrega por GitHub directo, instantánea fuente nativa y carpeta local independiente. |
| D03 | Checker estructural opcional, siete plantillas y adaptador idénticos a RD. La guía documenta la revisión equivalente y deja `STRUCTURE_VALID_ONLY` para la forma. |
| D04 | A INITIALIZE, B ADOPT y C MIGRATE usan un solo protocolo y una puerta común. Se probaron ruta desconocida, identidad o pin ambiguos, verificación, ACK y ref obsoleta. |
| D05 | El diagnóstico de gobierno precede a la decisión. La guía limita la inspección técnica a una dependencia o incertidumbre material. |
| D06 | B exige evaluar valor, costo y riesgo para adopción completa, parcial o nula. En los fixtures, adopción nula conservó el ref; adopción parcial y completa preservaron bytes de procesos y tracker, y los casos de alcance incompleto o invariante afectado se bloquearon. |
| D07 | Se reutiliza un grant suficiente ya verificado. Los casos de autoridad ausente y contradictoria bloquean el efecto; el ACK ausente también. |
| D08 | Se ejercitó revisión manual de forma, preparación sin checker y el contraste entre verificación equivalente y chequeo requerido sin alternativa. |

## Ejecución y custodia

- **19/19 regresiones** del contrato de transferencia, desde `tests/test_transfer_contract.py` de RD, blob `b413620c10d6c794378a6a738d80ff29f9ef890b`, colocado en un arnés local externo que apunta al módulo del sucesor. El producto no incorpora las pruebas. Los 15 casos históricos del builder ZIP quedan fuera de esta aceptación.
- **19/19 escenarios sintéticos de decisión y 3/3 verificaciones Git locales**, una por ruta. El caso de expectativa obsoleta rechazó un commit distinto con expectativa de ausencia en un ref existente. C preservó por blob el contrato congelado, el sobre legado, la asignación activa y el efecto UNKNOWN; se bloqueó el efecto dependiente. Las reglas del arnés son explícitas para estos fixtures. El arnés y sus rutas bajo `pcm-r2-harness/` fueron locales. Los pasos y salidas se depositan como evidencia. No se creó el commit opcional en dev.
- **Preparación offline observada** con carpeta independiente, sin .git, con un PATH que solo contenía cat y sha256sum, sin Python, herramienta de red ni descompresión. La sesión no efectuó llamadas de red. La capa del host no permitió aislar la red por espacio de nombres. Se leyó el material normativo, se cotejó el manifiesto y se produjo un borrador de INITIALIZE con estado PROPOSED. No se siguieron vínculos históricos ni se escribió a un proyecto.
- **Equivalencia de entrega** por los archivos del commit exacto. Se decodificaron 17 contenidos GitHub con ref fijada, se extrajeron los mismos 17 archivos de la instantánea nativa del proveedor y se cotejó una carpeta local independiente. Se comparó byte por byte y con los blobs del árbol, sin criterio de igualdad de archivo exterior.
- **Invariantes y perímetro.** Siete rutas editadas, una añadida, cinco retiradas y nueve blobs idénticos. El protocolo §§0–15 es idéntico a RD, incluido §7 y, con él, PQA-01/PQA-02. §16 conserva los mandatos previos y añade las reglas acotadas. §17 actualiza el enlace a la guía. INVENTORY.tsv y DIFF_RAW.txt fijan la identidad y el delta exactos. RD y RS conservan sus objetos históricos.
- **Publicación** no forzada con RD como HEAD esperado. Se verificaron el único padre, árbol exacto, modos, blobs y lectura de los 17 archivos desde el ref nuevo. Main, dev/portable y meta/project-control confirmaron sus SHAs de entrada.

## Alcance de la evidencia

Los escenarios y las escrituras Git de prueba son sintéticos y de autoría. Las pruebas históricas acreditan regresión del checker y contrato pactado, no una implementación automática de las rutas. La revisión local no prueba adopción externa, autenticación física, concurrencia del conector ni compatibilidad multiplataforma. Las integraciones y releases siguen bajo autoridad separada.

PCM-003 registra el retorno y encarga a PCM-PQA-001 revisar el sucesor exacto. El Owner audita los archivos por su pin antes de decidir aceptación.
