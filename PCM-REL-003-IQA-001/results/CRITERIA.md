# PCM-REL-003-IQA-001 · AC01–AC12 canónicos

Mapa autorizado por AUTHREQ-006 en `fb7f16179b0b47e6c959f48f3e15cfb70e5f87b2`, blob `cf24ffafb24c07b3174be659482bb8006969f10e`. Los IDs se usan por significado de este documento. La numeración derivada de la revisión anterior es evidencia histórica distinta.

| ID | Dictamen | Cobertura |
| --- | --- | --- |
| AC01 · Componentes funcionales obligatorios | PASS | Heredado y contrastado. Se conservan las 17 rutas, el manifiesto y todos los módulos. Solo guía/retorno/huella cambiaron, con referencias cruzadas resueltas. |
| AC02 · Recuperación directa por GitHub | PASS | Evidencia previa heredada. En este pin verifiqué la ref, objetos Git nativos y archivos exactos extraídos para las pruebas. |
| AC03 · Carpeta local y snapshot nativo | PASS | Heredado para el mecanismo de entrega. Carpeta local exacta de este pin cotejada y usada en QA. La comparación de tres transportes se ejecutó sobre el predecesor y no se repitió completa. |
| AC04 · Sin paquete, builder ni dependencia obligatoria externa | PASS | Heredado y contrastado por delta. 17 rutas iguales por nombre, 46 enlaces internos resueltos, sin enlace externo nuevo ni herramienta requerida nueva. |
| AC05 · Selección A/B/C | PASS | Heredado para precondiciones de entrada y contraste focalizado de sus desenlaces. A y B plena adoptan efectivamente; C diferencia pin distinto, recuperación y reconciliación autorizada con pin igual. |
| AC06 · Ambigüedad material antes del efecto | PASS | Heredado y contrastado en guía §§2, 6–7. UNKNOWN distinto de ausencia, PROPOSED distinto de BLOCKED, falta de estado material detiene el efecto. |
| AC07 · Reutilizar grants suficientes | PASS | Heredado, confirmado en §2 y gate §6. Casos focalizados con alcance válido, falta de grant y ACK. |
| AC08 · Adopción completa, limitada o nula | PASS | Retestado F01. B limitada distingue referencia de adopción y admite checkpoint de alcance solo si existe. B nula conserva proceso/ref y devuelve por ruta autorizada. Decisión pendiente no se representa como NO ADOPTION. |
| AC09 · Continuidad de adopción y migración | PASS | Retestado F01. Checkpoint original preservado para C con mismo pin, HEAD observado y publicación separados, UNKNOWN retenido. C a pin diferente registra adopción efectiva y conserva predecesor. |
| AC10 · Equivalente con herramienta no disponible | PASS | Retestado F02. Literales exactos, 9 casos de forma comparados con checker, cinco condiciones de custodia/herramienta, forma separada de autoridad. |
| AC11 · Garantías anteriores del protocolo | PASS | Heredado y contrastado por identidad de protocolo, migración, adaptador y checker, 19/19 regresiones externas y rechazo Git local de HEAD obsoleto. PQA-01/PQA-02 conservan cierre. |
| AC12 · Sin artefactos solo de desarrollo | PASS | Heredado, reconfirmado con árbol completo. La evidencia y los scripts de QA viven en la rama de artefactos. |

F01 y F02 cierran con la evidencia focalizada. El alcance heredado queda asociado al informe exacto del predecesor `af7070930f232f0a455296ea065f99bf8fd1b62b`, blob `cacfc4a9df7585b1bbac3820798bde892656d5d7`, y al contraste de las 14 rutas byte-idénticas del nuevo candidato.
