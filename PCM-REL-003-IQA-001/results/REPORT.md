# PCM-REL-003-IQA-001 · Dictamen técnico independiente

**PASS técnico del sucesor exacto. F01 CLOSED. F02 CLOSED.** El retorno distingue desenlace, autorización y efecto. La revisión manual enumera la clasificación exacta y conserva la comprobación separada de custodia y autoridad. La auditoría de archivos y la aceptación del Owner son decisiones posteriores bajo AUTHREQ-003 C HOLD.

| Objeto | Pin verificado |
| --- | --- |
| Sucesor | `7d7365d93a396aa2cd10b5941da4149d8a3f6de5`, árbol `8d178111845c062db7fc80412e86c55145db7af0`, único padre `32b3ea0d2752c34b06df84f384b7028d0294b2e6`, árbol `71e68141eee1077514a43fd9ab9ee231dce59cb3` |
| Encargo | `b7c8108d16954c9b4a47448bc7234e1faa4a7f5e`, blob `90d53ed2ae0d40de97583822bca604480e2021ec`, 5.714 bytes, SHA-256 `8f42a8e086bc7c8fa1c4d70b5587e404c266cf657921e32a56f454a50eeb2dce` |
| Grant y alcance | AUTHREQ-006 `224729298d6838a6a428e482b790a6b0474e4399`, blob `fd7727f26457fbc26601c11db4f4a1bf0c919a32`; propuesta `fb7f16179b0b47e6c959f48f3e15cfb70e5f87b2`, blob `cf24ffafb24c07b3174be659482bb8006969f10e` |
| ACK | `f3fe94a92dc9a8d11c370c638eefff330bd4e5cf`, blob `251b50111a00e584749c0b1ac766e433557d248f`, SHA-256 `da822645f71c34a5f4bb780847fe24cc7c209b97168855be7727181aa6b4b93e`, 1.541 bytes |
| Únicas rutas modificadas | `START_HERE.md` blob `200015eccb221d40a78a08ab4841aafcd1c6a5dc`, `templates/BOOTSTRAP_RETURN.md` blob `0255d23066cca307cedbf952689bc4d47e302bdf`, `MANIFEST.sha256` blob `364fb7d26e57052c7914fc8c28785c71b1c96926`; bajo `bootstrap/successor/` |
| Protocolo y checker idénticos | Protocolo `c798b860205fd777d0b875bb84527e1ac90e0ae9`, checker `3db949e8038833ac2e686df24b477cea4b6e04c4` |

PCM-PQA-001 formuló F01/F02 como revisor previo, sin autoría en el sucesor. La cuenta visible fue KhaosMagnus (328893145). La identidad física independiente permanece NOT_VERIFIED. Verifiqué por GitHub el ACK durable a las 07:37:21 UTC del 14 de diciembre de 2026, antes de la ejecución observable a las 07:37:33 UTC.

## F01 · CLOSED

La guía §§2, 6–7 y BOOTSTRAP_RETURN distinguen siete desenlaces exactos. §6, líneas 72–76, condiciona la publicación a una escritura real autorizada. La tabla en líneas 84–90 y los campos de la plantilla separan pin de referencia, pin adoptado, checkpoint de adopción, checkpoint limitado, HEAD observado y publicación. Las instrucciones de configurar y mapear registros en §§3–5 aplican al alcance aprobado y sus registros pertinentes. Las ramas sin escritura disponen de destino autorizado de retorno y conservan los registros y refs receptores.

- A, B plena y C con migración efectiva requieren decisión competente, pin/digest adoptado, checkpoint efectivo y escritura condicional verificada cuando corresponda.
- B limitada diferencia alcance y exclusiones del registro de adopción. Para uso limitado sin adopción formal fija el pin/digest de referencia y N/A razonado para pin adoptado y checkpoint. El checkpoint de alcance solo se identifica si existe.
- B sin adopción requiere decisión competente y motivo. Permite devolver por la ruta diagnóstica autorizada conservando proceso y ref, con ausencia verificada distinguida del estado UNKNOWN. Una decisión pendiente y una carencia de autoridad para el efecto permanecen distinguibles de NO ADOPTION.
- C con mismo pin conserva el checkpoint original tanto en lectura como en reconciliación separadamente autorizada. El retorno de solo lectura no inventa publicación. La reconciliación identifica su revisión propia. UNKNOWN se mantiene, con bloqueo de efectos dependientes, sin adjudicar ese efecto por haber recuperado el registro.

Los 18 casos de retorno del arnés independiente cubren esos desenlaces y los negativos de autoridad, ACK, destino, alcance, datos no verificables y UNKNOWN. En Git local hice tres grupos de pruebas. A verificó evidencia previa y rechazó con expected-head un commit distinto basado en la revisión obsoleta. B conservó la ref al devolver un diagnóstico sin adopción en evidencia y mantuvo los blobs al publicar alcance limitado separado. C mantuvo ref durante lectura, conservó el checkpoint en una reconciliación autorizada y un lector fresco recuperó la continuidad y el efecto retenido. El fixture expresa sus oráculos sintéticos y ejerce Git real en un bare local.

## F02 · CLOSED

START_HERE §5, líneas 62–68, prescribe exactamente PUBLIC_CLEARED y RESTRICTED, con distinción de mayúsculas y obligación de valor cadena. Preserva STRUCTURE_VALID_ONLY, límites de tipos y revisión semántica posterior. RESTRICTED requiere custodia privada autorizada y localizador seguro. La verificación de origen, digest, actor, correlación y ACK sigue separada. El reemplazo manual equivalente puede satisfacer la forma cuando el checker no está disponible. Si un chequeo obligatorio carece de alternativa, se detiene el efecto y la lectura segura sigue disponible.

La revisión comparó ambos valores positivos y siete negativos (minúsculas, INTERNAL, campo ausente, nulo, entero, booleano y lista) contra el checker exacto. Los cinco casos adicionales de custodia y disponibilidad probaron el oráculo de efectos, incluida ruta pública para material restringido, localizador inseguro y falta de alternativa. Material de prueba exclusivamente sintético.

## Custodia e invariantes

Verifiqué 17/17 rutas regulares modo 100644, las tres modificaciones permitidas, 14 blobs idénticos y cero altas/bajas. Las 15 huellas internas coinciden y cambian solo dos entradas. Validé los 46 enlaces internos y sus fragmentos. Los enlaces externos históricos están en archivos intactos. Las nueve huellas de evidencia del autor, su sobre íntegro, sidecar y punteros coinciden. El arnés del autor quedó como evidencia de procedencia, y los oráculos independientes se formularon desde guía, plantilla, §7 y alcance fijado.

Ejecuté 19/19 regresiones de transferencia con el blob histórico RD `b413620c10d6c794378a6a738d80ff29f9ef890b` en un arnés externo sobre el módulo exacto. PQA-01 y PQA-02 conservan cierre. La matriz CRITERIA.md distingue el AC01–AC12 canónico del mapa derivado anterior, identifica evidencias heredadas y detalla el contraste focalizado. Se preserva el PASS de las formas de entrega del predecesor donde el mecanismo sigue intacto. En este pin cotejé los bytes de los 17 archivos de la carpeta extraída, sin repetir las tres formas de entrega ni los ensayos del builder histórico.

## Límites y paso siguiente

La ejecución se realizó en Linux, Git 2.56.1 y CPython 3.12.16, con fixtures locales y autoridad sintética. Autenticación física, elegibilidad del revisor de PR, otros entornos, adopción real, integración y publicación siguen fuera de la prueba. El PASS cubre el candidato exacto y el cierre técnico F01/F02. PCM-003 puede registrar el resultado y entregar al Owner los archivos por pin para su auditoría y decisión de aceptación exacta. Integración, release y permisos quedan bajo AUTHREQ-003 C HOLD.

- [Entrada de auditoría para el Owner](https://github.com/KhaosMagnus/Project-Control/blob/7d7365d93a396aa2cd10b5941da4149d8a3f6de5/README.md)
- [Guía con desenlaces y comprobación manual](https://github.com/KhaosMagnus/Project-Control/blob/7d7365d93a396aa2cd10b5941da4149d8a3f6de5/bootstrap/successor/START_HERE.md)
- [Plantilla de retorno corregida](https://github.com/KhaosMagnus/Project-Control/blob/7d7365d93a396aa2cd10b5941da4149d8a3f6de5/bootstrap/successor/templates/BOOTSTRAP_RETURN.md)
- [Encargo](https://github.com/KhaosMagnus/Project-Control/blob/b7c8108d16954c9b4a47448bc7234e1faa4a7f5e/handoffs/PCM-REL-003-IQA-001_PCM-PQA-001_FOCUSED_F01_F02_REQA_2026-12-14.md)
