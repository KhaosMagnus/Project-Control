# Traslado del contrato a revisión manual

Comparé la regla escrita de START_HERE §5, el ejemplo y los casos de la plantilla, el protocolo §7 y el checker exacto del sucesor. El ACK durable de la QA y el despacho registrado aportan el caso operativo de correlación. Los dos campos de clasificación de prueba descritos abajo usan datos sintéticos exclusivamente.

| Regla | Cobertura en el procedimiento escrito |
| --- | --- |
| Forma completa y tipos | El JSON de la plantilla enumera 11 campos de primer nivel, tres de actor y cinco de artefacto. START_HERE §§5, líneas 62–65, pide comparar conjuntos y tipos y revisar el original. |
| Valores y límites | Tipos de mensaje enumerados en §7. IDs ASCII de 1–128 y primer carácter alfanumérico; cadenas requeridas no vacías; SHA-256 minúsculo; entero no negativo para bytes. Un booleano JSON es un tipo distinto. |
| Duplicados | Leer el sobre original para detectar claves repetidas antes de cualquier normalización. START_HERE también distingue duplicación del par locator/revision. |
| Correlación estructural | reply_to nulo o ID distinto; requerido para ACK/REPORT. Correlación de extremos completos y assignment_id en respuestas directas se cotejan contra el original. La asignación causal usa el despacho y autoridad propios. |
| Clasificación exacta | START_HERE línea 65 exige un valor permitido. Los documentos enlazados ofrecen el literal PUBLIC_CLEARED en el ejemplo y describen el material restringido y su custodia, pero no enumeran el literal RESTRICTED ni el conjunto cerrado. El código, línea 45, acepta únicamente PUBLIC_CLEARED y RESTRICTED. |
| Semántica y efecto | El checker emite STRUCTURE_VALID_ONLY. Se requieren lectura de pines, bytes, alcance, autoridad efectiva, ACK durable antes de actuar y ruta privada para material restringido. El efecto se detiene cuando un chequeo obligatorio carece de alternativa suficiente. |

En la regresión exacta pasaron los casos de valor desconocido, clasificación mal tipada, puntero RESTRICTED solo estructural, booleano/negativo, digests y claves duplicadas. Esa cobertura verifica el checker. El contraste con la documentación muestra que, aplicando el camino manual escrito, un caso PUBLIC_CLEARED puede verificarse y un evaluador puede recuperar RESTRICTED del checker leyendo su fuente. El procedimiento manual carece de una lista completa en los documentos que instruye consultar. Caso de cierre: con solo Markdown, aceptar RESTRICTED como forma válida y exigir la custodia privada; rechazar restricted e INTERNAL como forma inválida; diferir la autenticación y autorización a la verificación semántica.
