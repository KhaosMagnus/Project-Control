# PCM-DEV-002 · Retorno para PCM-003

**Estado del candidato** — PUBLICADO EN DEV / LISTO PARA QA INDEPENDIENTE. Desarrollo y evidencia de autoría bajo PCM-003-AUTHREQ-002, sin decisión de aceptación.

| Identidad | Revisión |
|---|---|
| Transferencia recibida | PCM-DEV-002-T01 |
| Instancia | PCM-DEV-001 / PORTABLE_DEVELOPER |
| Control | `1dc39b07031dc623fbaba17ac6b3348db672ea8c`, blob de encargo `d7c5aef2af46d714990076e246d9660aca540780` |
| Autoridad | `d33be86656b4dc61cf008734d803833238be87f7`, blob `24db19c8240ffc35a4573e765dc045a1f0e6d4ec` |
| Base | `0c7936bc0e4f5f7aa3fd41c7699acbec3ee1ba8e` |
| Fuente S | `e056e2dc33435eb14981f57c0d19faeae01de85d` |
| Candidato y distribución D | `43ec0c0ea6e3b39b86bbd2c2c3b8799b1d687740` |
| ZIP | Git blob `fe27152a89f33e47d301dece238aa992f057cd0d`, 78,271 bytes, SHA-256 `016009201d3f6e0334778846bbf94cb942a507bc80da4b732da4d9076aba2f98` |

Se publicaron 20 rutas autorizadas. S incorpora el builder, el protocolo candidato, el contrato único de transferencia, el adaptador de intercambio, la recepción de mejoras y la guía y plantillas de gobierno inicial. D agrega ZIP y sidecar. Las rutas y las huellas por insumo constan en `BUILD_ATTESTATION.md` y `PAYLOAD.tsv`.

La publicación en `dev/portable` usó actualización no forzada, con HEAD esperado `0c7936bc0e4f5f7aa3fd41c7699acbec3ee1ba8e` y ascendencia verificada. Se verificaron padres, árboles, inventario de cambios, ZIP y sidecar por lectura de GitHub. Las lecturas posteriores confirmaron `main` en `6d6f3639bc0cb84bc76845ad66f859e3fa1117bb` y `meta/project-control` en `1dc39b07031dc623fbaba17ac6b3348db672ea8c`. El alcance de cambios preserva los originales v1.0, R1–R8 y ENF.

**Pruebas de autoría** — 53/53, dos construcciones idénticas con Python 3.12.16 y Git 2.56.1 en Linux y un arranque local con repositorio vacío, depósito y lectura exacta. El fixture cubrió el rechazo de creación con expectativa de ausencia obsoleta y la validación estructural de un REPORT extraído. No hubo despliegue, adopción externa ni prueba interplataforma. Las pruebas del validador no verifican identidad o autoridad del remitente.

**Alcance** — El ZIP incluye los 14 documentos del inventario R5 §9 y un validador opcional, más el manifiesto. La ficha de autorización, la migración y la recepción de mejoras son documentales. Quedan diferidos los mecanismos I–V de R5 (IMP-01 a IMP-05) en su alcance completo, R8 N01/N02, IMP-07 completo y aplicación de ENF en el sucesor. Las decisiones de aceptación, integración y release permanecen reservadas. Las reglas de publicación en productores externos y la concurrencia del conector no se ensayaron.

**Siguiente acción de PCM-003** — Registrar este retorno, verificar el expediente y encargar QA independiente sobre D, anclando S para las reproducciones. La aceptación del candidato es una decisión posterior.
