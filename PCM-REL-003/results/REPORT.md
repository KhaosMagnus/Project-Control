# PCM-REL-003 · Corrección focalizada F01/F02

**Sucesor publicado para re-QA independiente.** PCM-DEV-001 devuelve a PCM-003 la corrección acotada por PCM-003-AUTHREQ-006. El dictamen REVISE del predecesor y sus resultados positivos conservan su alcance histórico.

| Identidad | Valor verificado |
|---|---|
| Control y autoridad | `224729298d6838a6a428e482b790a6b0474e4399`, grant `fd7727f26457fbc26601c11db4f4a1bf0c919a32`, encargo `748739ed184649aabb8e935388835a66e51a195d` |
| Propuesta y AC01–AC12 | `fb7f16179b0b47e6c959f48f3e15cfb70e5f87b2`, blob `cf24ffafb24c07b3174be659482bb8006969f10e` |
| QA y recibo de partida | `af7070930f232f0a455296ea065f99bf8fd1b62b`, QA blob `cacfc4a9df7585b1bbac3820798bde892656d5d7`; recibo `b751d3012f84f2b3fa348503f8ec445e6454ee33` |
| ACK durable antes de editar | `5fe0d6f14b62485c3f597c6884453af25650ae25`, `PCM-REL-003/intake/ACK.json` |
| Base y único padre | `32b3ea0d2752c34b06df84f384b7028d0294b2e6`, árbol `71e68141eee1077514a43fd9ab9ee231dce59cb3` |
| Sucesor | `7d7365d93a396aa2cd10b5941da4149d8a3f6de5`, árbol `8d178111845c062db7fc80412e86c55145db7af0`, rama `release/bootstrap-v2.0.0` |
| Manifiesto interno | Blob `364fb7d26e57052c7914fc8c28785c71b1c96926`, SHA-256 `a152ba510eb3bda800ae9245c292142b317c1176438b247223e8d6d2057b21c1` |

## F01 y F02

F01 queda atendido en la guía y el retorno común. El resultado distingue adopción completa, adopción limitada, no adopción, recuperación de solo lectura y publicación de reconciliación al mismo pin. PROPOSED y BOOTSTRAP BLOCKED son estados aparte. El pin de referencia, el pin formalmente adoptado, el checkpoint de adopción o de alcance limitado, el HEAD observado y la revisión de publicación tienen campos y reglas de aplicabilidad separados. El resultado B sin adopción requiere una decisión competente y un destino de retorno autorizado. C al mismo pin conserva el checkpoint original y los efectos UNKNOWN. La puerta de publicación regula las escrituras autorizadas con los requisitos previos de autoridad, ACK, verificación y estado esperado.

F02 queda atendido en la revisión manual de START_HERE. Los únicos literales son PUBLIC_CLEARED y RESTRICTED, con sensibilidad a mayúsculas. RESTRICTED requiere custodia privada autorizada y locator seguro aun cuando pase la revisión de forma. Se rechazan restricted, INTERNAL, la ausencia del campo y valores de otro tipo. STRUCTURE_VALID_ONLY conserva su alcance. La guía exige comprobaciones independientes de custodia, autoridad, evidencia, correlación y ACK.

## Perímetro y pruebas de autoría

- Solo cambian START_HERE (blob `200015eccb221d40a78a08ab4841aafcd1c6a5dc`), BOOTSTRAP_RETURN (blob `0255d23066cca307cedbf952689bc4d47e302bdf`) y MANIFEST. Permanecen 17 archivos regulares y 14 blobs idénticos, incluidos protocolo, migración, checker, adaptador y seis plantillas.
- Se verificaron 15 entradas del manifiesto y 46 enlaces relativos con sus anclas aplicables. RETURN_FIELD_MATRIX.tsv registra 12 escenarios sintéticos con observaciones Git locales. Incluye ausencia de autoridad y ACK, distinta expectativa obsoleta, B sin efecto y con retorno separado, B limitada sin pin formal, y C con original y HEAD distintos, efecto UNKNOWN y reconciliación autorizada.
- Siete casos de clasificación compararon el camino documental con el checker exacto. Cuatro vectores separaron forma, ruta privada y verificación alternativa de un requisito obligatorio. Pasaron 19/19 regresiones del arnés externo histórico RD, blob de pruebas `b413620c10d6c794378a6a738d80ff29f9ef890b`, contra el checker del sucesor.
- La publicación fue no forzada con la base exacta como HEAD esperado. Se cotejaron el único padre, el árbol, los modos y los bytes de los 17 archivos al releer la rama publicada. Main, dev/portable y meta/project-control confirmaron sus SHAs de entrada.

## Trazabilidad al AC canónico

| AC | Evidencia y disposición de autoría |
|---|---|
| AC01 | Inventario completo y manifiesto verificados. El retorno modificado conserva su lugar en la plantilla oficial. |
| AC02 | Recuperación por ref y GitHub verificada en el sucesor mediante Git y lectura del candidato. |
| AC03 | Equivalencia de carpeta e instantánea nativa verificada por QA del predecesor. No se repitió el ensayo completo. |
| AC04 | Perímetro idéntico y sin dependencia adicional en el delta. Se conserva la evidencia previa de preparación local. |
| AC05 | A/B/C conservan sus entradas. Revisión documental de desenlaces y contraste con los casos focalizados. |
| AC06 | PROPOSED, BLOCKED y conflicto de expectativa se distinguen de los resultados terminales. |
| AC07 | Reuso de grants en la guía permanece. Los casos sin autoridad o ACK dejan el efecto en espera. |
| AC08 | Casos B completa, limitada y nula con campos aplicables, alcance o ausencia expresos. |
| AC09 | Matriz y comprobación Git de checkpoint original, publicación separada y conservación de UNKNOWN. |
| AC10 | Clasificación exacta, alternativa equivalente y bloqueo cuando el chequeo requerido sigue indisponible. |
| AC11 | Protocolo íntegro y regresiones de transferencia y guardas focalizadas. |
| AC12 | 17 rutas regulares y cero adiciones o eliminaciones. El arnés es evidencia externa al producto. |

## Reproducción y límites

Con un checkout limpio en el sucesor, ejecutar `python3 -B /ruta/al/focused_checks.py /ruta/al/checkout /ruta/nueva/de/evidencia`. Se requiere acceso a los objetos Git de la base y RD. Con Python 3.12.16 y Git 2.56.1, el arnés revisa los documentos exactos, deposita las matrices y vuelve a usar las pruebas históricas en un directorio temporal. Los escenarios aplican decisiones explícitas a fixtures de Git local. La evidencia carece de una adopción externa, validación de identidad física, prueba de concurrencia del conector o verificación multiplataforma. La QA y la decisión del Owner recaen sobre el sucesor exacto.

PCM-003 registra el retorno y encarga a PCM-PQA-001 la re-QA focalizada de F01/F02. La auditoría y aceptación del Owner siguen pendientes.
