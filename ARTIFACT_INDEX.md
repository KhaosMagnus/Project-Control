# PCM-001 — Índice de artefactos (ubicaciones honestas)

**Principio:** este índice no crea una copia de los objetos. `EXTERNAL / NOT IN THIS REPOSITORY` significa que un nuevo coordinador debe recuperar el archivo por nombre y digest, y que **no** puede afirmar haberlo leído únicamente por ver el índice. No se vuelcan mensajes privados originales a un repo público sin clasificación.

| Objeto | Identidad exacta | Estado / disponibilidad |
|---|---|---|
| Protocolo genérico v1.0 FROZEN | Git blob `1ac3689c1e811d1594291afee6b2c1c6efd093d0` @ `KhaosMagnus/YU3DOH-Carder` commit `056adb5097b7ce067082782e8d8c92b42db9082a` | HISTÓRICO EN GITHUB FUENTE; no publicado en `main` maestro |
| Bootstrap v1.0 | `bootstrap/dist/PROJECT_CONTROL_BOOTSTRAP-v1.0.zip`, blob `13eae102d5aed553d4fb3a023ab77b71601306b2`, mismo commit origen | HISTÓRICO EN GITHUB FUENTE; no adoptado en maestro |
| Política de procedencia local R3 | `PCM-GOV-PROV-DES-003_ATTRIBUTION_CONTRACT_R3_CORRECTIVE_DRAFT_2026-11-20.md` SHA-256 `325bd44c8ab572cd7229219d7f08325e170c0e0797f9025c1abae4abb0a10cad` | OWNER ACCEPT LOCAL; TEXTO EXTERNO, no publicado aquí |
| Decisión Owner de aceptación R3, constancia GPT | `PCM-GOV-PROV-R3-ACCEPTANCE-001_LOCAL_OWNER_DECISION_RECORD_2026-11-21.md` SHA-256 `ac4e43a0d123aaa8c32b35b38699132338e791970237c3194442b57b37b8ac81` | EXTERNO, constancia documental; no reemplaza mensaje original |
| Re-QA R3 GPT | `PCM-GOV-PROV-IQA-002_INFORME_REQA_INDEPENDIENTE.md` SHA-256 `a24c116f02399946ccf7f7aaab11a460d0679af6d174e5d15fbe471434a2fb61` | EXTERNO, `DESIGN PASS (CONDITIONAL)` |
| Re-QA R3 Grok | `PCM-GOV-PROV-IQA-002_GROK_FOCUSED_R3_REQA_REPORT.md` SHA-256 `61b68c3ede0823d4286f73214e69b624c1b968709b09e14acc943942670bb7c9` | EXTERNO, `DESIGN PASS (CONDITIONAL)` |
| Corrección histórica CORR-001 R2 | `PCM-GOV-PROV-CORR-001_R2_ATOMIC_ADDITIVE_PROVENANCE_CANDIDATE_2026-11-21.md` SHA-256 `d68d6563c94e2141a76e5126ca1d513974b82df9bee3fd3358afde8d21256572` | EXTERNO, `DOCUMENTARY REVISE` tras QA discrepante |
| CORR-001 R2 QA GPT | `PCM-GOV-PROV-CORR-001-IQA-001_INFORME_QA_INDEPENDIENTE.md` SHA-256 `918859b5bfc6bf8601f61a48ea2708f9d8399f2d52467a594f0fd94474f25c6e` | EXTERNO, `DOCUMENTARY REVISE` |
| CORR-001 R2 QA Grok | `PCM-GOV-PROV-CORR-001-IQA-001_GROK_FOCUSED_PROVENANCE_QA_REPORT.md` SHA-256 `073963740c2a6d1b0c27c4a5d4a640c39adcaf2859f6a07250d374ef2f2e3a38` | EXTERNO, `DOCUMENTARY PASS (CONDITIONAL)` |
| CORR-001 R3 corrección preparada | `PCM-GOV-PROV-CORR-001_R3_ATOMIC_PROVENANCE_CORRECTIVE_CANDIDATE_2026-11-21.md` SHA-256 `f4317eaae4047086d32e00247e5e6f36e01c7e2d6a5c0b87f086eab524291d09` | EXTERNO; QA R3 NO AUTORIZADA, NO ACEPTADO |
| Enmienda unipersonal G2-B | `PCM-001_G2-B_P8_UNIPERSONAL_AUTHORITY_AND_REVIEW_AMENDMENT_DRAFT_2026-11-20.md` SHA-256 `410c12a8f2f46ac20322a6ec76d76e038c9b7979a565044d6db8ee5cec29ca76` | EXTERNO; OWNER ACCEPTANCE PENDING |

**Publicación siguiente:** no copiar indiscriminadamente el archivo local completo al repositorio público. Registrar allowlist de artefactos clasificados antes de importarlos. Un archivo con hash es evidencia de bytes, no autenticación del emisor ni aprobación de su contenido.

## Archivo nuevo verificado — PCM-P0-ARCHIVE-001 (2026-11-22)

| Ubicación de publicación | SHA-256 origen | Disposición |
|---|---|---|
| `records/provenance/PCM-GOV-PROV-DES-003_ATTRIBUTION_CONTRACT_R3_CORRECTIVE_DRAFT_2026-11-20.md` | `325bd44c8ab572cd7229219d7f08325e170c0e0797f9025c1abae4abb0a10cad` | Fuente original archivada sin cambios |
| `records/provenance/PCM-GOV-PROV-IQA-002_INFORME_REQA_INDEPENDIENTE.md` | `a24c116f02399946ccf7f7aaab11a460d0679af6d174e5d15fbe471434a2fb61` | Fuente original archivada sin cambios |
| `records/provenance/PCM-GOV-PROV-IQA-002_GROK_FOCUSED_R3_REQA_REPORT.md` | `61b68c3ede0823d4286f73214e69b624c1b968709b09e14acc943942670bb7c9` | Fuente original archivada sin cambios |
| `records/provenance/PCM-GOV-PROV-R3-ACCEPTANCE-001_LOCAL_OWNER_DECISION_RECORD_2026-11-21.md` | `ac4e43a0d123aaa8c32b35b38699132338e791970237c3194442b57b37b8ac81` | Fuente original archivada sin cambios |

**Inventario y restricciones:** `inventory/PCM-P0-DOCUMENTARY_RECONCILIATION_2026-11-22.md`. **Versionado:** `proposals/PCM-VERSIONING-001_SEMVER_POLICY_PROPOSAL_2026-11-22.md` (NO ADOPTED). Para estos cuatro documentos se debe usar la ubicación interna más reciente en vez de la marca anterior EXTERNAL; los registros históricos del índice se conservan como checkpoint previo.

## Archivos incorporados: PCM-P0-ARCHIVE-002 — 2026-11-22

| Archivo en `meta/project-control` | SHA-256 original | Estado |
|---|---|---|
| `records/provenance/PCM-GOV-PROV-CORR-001_R2_ATOMIC_ADDITIVE_PROVENANCE_CANDIDATE_2026-11-21.md` | `d68d6563c94e2141a76e5126ca1d513974b82df9bee3fd3358afde8d21256572` | R2 revisado y no aceptado |
| `records/provenance/PCM-GOV-PROV-CORR-001_R3_ATOMIC_PROVENANCE_CORRECTIVE_CANDIDATE_2026-11-21.md` | `f4317eaae4047086d32e00247e5e6f36e01c7e2d6a5c0b87f086eab524291d09` | R3 candidato pendiente |
| `records/provenance/PCM-GOV-PROV-CORR-001-IQA-001_INFORME_QA_INDEPENDIENTE.md` | `918859b5bfc6bf8601f61a48ea2708f9d8399f2d52467a594f0fd94474f25c6e` | GPT QA R2 REVISE |
| `records/provenance/PCM-GOV-PROV-CORR-001-IQA-001_GROK_FOCUSED_PROVENANCE_QA_REPORT.md` | `073963740c2a6d1b0c27c4a5d4a640c39adcaf2859f6a07250d374ef2f2e3a38` | Grok QA R2 PASS CONDITIONAL |
| `records/provenance/PCM-GOV-PROV-CORR-001_R2_DUAL_QA_CONSOLIDATION_AND_R3_DISPOSITION_2026-11-21.md` | `1e32610b82f4eab020fd0e6b9be5b4ba5221724efbc4dc57a13ef62ba655d644` | Conciliación / propuesta R3 |

Archivo de custodia: `inventory/PCM-P0-ARCHIVE-002_CORR_CUSTODY_AND_VERSIONING_2026-11-22.md`. Nota de decisión: `decisions/PCM-VERSIONING-001_OWNER_SCOPE_CLARIFICATION_2026-11-22.md`.

## PCM-P0-ARCHIVE-003 — 2026-11-22

Índice de once fuentes originales de recepción y G2-A: `inventory/PCM-P0-ARCHIVE-003_G2A_CHAIN_2026-11-22.md`. Los ficheros se localizaron en `records/initial/` y `records/g2a/`, con SHA-256 individuales y blobs verificables. Conservación aditiva; no aceptación implícita.

## PCM-P0-ARCHIVE-004 — 2026-11-22

El expediente G2-B contiene ahora 24 originales preservados en `records/g2b/`. Tabla completa de nombres y SHA-256: `inventory/PCM-P0-ARCHIVE-004_G2B_EVIDENCE_CHAIN_2026-11-22.md`. No asumir que un documento cuyo título dice Owner decision es una decisión primaria si su emisor real es GPT. Se mantienen el STOP P5→P6 y las reservas históricas.

## P0 archivo 005 — 2026-11-22

Otros 22 originales con identidad Git/SHA y estado histórico propio: `inventory/PCM-P0-ARCHIVE-005_PLANNING_AND_PROVENANCE_2026-11-22.md`; rutas enumeradas allí. Estos archivos complementan, no superseden, las fuentes G2-A/G2-B previamente archivadas.

## Archivo residual P0 — 2026-11-22

`inventory/PCM-P0-CUSTODY-001_REMAINING_LOCAL_SOURCES_2026-11-22.md` identifica los 41 originales no publicados de la instantánea local de 107, con SHA-256 y tamaño, y el requisito de una vía de recuperación privada. Las fuentes archivadas GitHub ya ascienden a 66. El catálogo no es sustituto de bytes originales.

## PCM-P0-CUSTODY-002 — 2026-11-22

Cuatro originales QA G2-A en `records/g2a/` archivados con SHA en `inventory/PCM-P0-CUSTODY-002_RECONCILED_RESIDUAL_CATALOG_2026-11-22.md`. El catálogo de fuentes residuales vigente pasa a `inventory/PCM-P0-CUSTODY-002_RECONCILED_RESIDUAL_CATALOG_2026-11-22.md`; su predecesor CUSTODY-001 conserva validez como corte histórico. Total 70 originales; 37 entradas en el catálogo residual (una identidad alias duplicada).

## Matriz de utilidad documental — PCM-P0-RETENTION-001 (2026-11-22)

`inventory/PCM-P0-RETENTION-001_EVIDENCE_VALUE_AND_PRIVACY_ASSESSMENT_2026-11-22.md` añade disposición propuesta para las 37 entradas de CUSTODY-002. No sustituye sus SHA originales ni autoriza eliminación. Distinguye cuatro ZIP congelados pendientes, ocho paquetes candidatos a descarte condicionado, cuatro imágenes de diagnóstico, veinte Markdown no publicados y un alias ya custodiado. El repositorio privado adicional sigue **NOT DECIDED**.

## PCM-P0-CUSTODY-003 — 2026-11-22

Se añaden 6 fuentes originales en `records/g2a` y `records/provenance`; digests en `inventory/PCM-P0-CUSTODY-003_PUBLIC_ARCHIVE_AND_RESTRICTED_RECAP_2026-11-22.md`. 14 resúmenes sanitizados se agrupan en `records/sanitized/PCM-P0_G2A_ADMINISTRATIVE_AND_QA_SUMMARIES_2026-11-22.md`, sin sustituir original. Nueve auxiliares ZIP y sus SHA en `inventory/PCM-P0_AUXILIARY_ZIP_MEMBERS_DISPOSITION_2026-11-22.md`. Retención de cuatro ZIP exactos históricos sigue PENDING para QA abierta.

## PCM-P1-PREP-001 — 2026-11-22

Matriz de fuente del estándar/ZIP v1.0, manifest, 6 plantillas, adaptador, builder y reporte ZIP-001: `planning/PCM-P1-PREP-001_PORTABLE_BOOTSTRAP_EXTRACTION_READINESS_2026-11-22.md`, origen Git `056adb5097b7ce067082782e8d8c92b42db9082a`. Este inventario es de **referencias históricas verificadas en GitHub** y no evidencia de importación a `main`. `PCM-VERSIONING-001` sigue propuesta normativa sin adopción.

## PCM-P1-INIT-001 / 2026-11-22

Dev snapshot `dev/portable@e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6`, parent `6d6f3639bc0cb84bc76845ad66f859e3fa1117bb`; historical frozen v1.0 11-file source, ZIP SHA-256 `c3c5cb0c896d7e11696948e7677d74ea077a87d27350064b1ad6d521ceb74f6e`, and legacy builder imported without altering source bytes. Custody and SHA trace `operations/PCM-P1-INIT-001_DEV_WORKSPACE_IMPORT_RETURN_2026-11-22.md`. This is not a release or QA acceptance.

## PCM-GOV-AUTHREQ-001 — Mejora pendiente de solicitud explícita (2026-11-22)

- **Artefacto propuesto:** `proposals/PCM-GOV-AUTHREQ-001_EXPLICIT_AUTHORIZATION_REQUEST_GATE_2026-11-22.md`, nuevo en `meta/project-control`; `PROPOSED / OPEN / NOT ADOPTED`. Recuperar su blob SHA desde el commit de publicación; no inventar auto-referencia.
- **Defecto documentado:** recomendación del agente ≠ solicitud formal de autorización. El incidente PCM-002 reveló omisión del gate de solicitud en una entrega documental (sin escritura no autorizada).
- **Autoridad de publicación:** mensaje Owner `PCM-002-AUTHREQ-001 — GRANTED` limitado a tres archivos; no adopción del requisito.
- **Fuentes de contraste:** protocolo v1.0 FROZEN, blob `1ac3689c1e811d1594291afee6b2c1c6efd093d0`; política de procedencia R3, blob `9ed659715a47a199df4b21005382c68678958dc8`; aceptación local R3, blob `107aab1f7332849385737655bb171da1b712980a`.
- **Próxima ruta:** evaluación documental y propuesta de integración en versión sucesora, sujetas a nuevas autorizaciones.

## PCM-GOV-AUTHREQ-DES-001 — Design follow-up (2026-11-22)

- **Design draft:** `planning/PCM-GOV-AUTHREQ-DES-001_AUTHORIZATION_REQUEST_GATE_DESIGN_2026-11-22.md`; `NOT FROZEN / NOT QA ACCEPTED / NOT ADOPTED`. Proposed types: `RECOMMENDATION`, `AUTHORIZATION_REQUEST`, `AUTHORIZATION_DECISION`, `EXECUTION_RECORD`, `VERIFICATION_RETURN`; 10 rules, 14 criteria and 18 unexecuted test cases.
- **Source:** `PCM-GOV-AUTHREQ-001` original proposal blob `bb58d83874f662a4640a303557982d3ff2a1db0f`. Owner direct next-stage direction was observed in PCM-002 chat and is a secondary attributed record for external readers without the original message.
- **Documentary authority:** continuation to design and publication on `meta/project-control` interpreted from current Owner direction; no QA/integration/product-code authorization. Resolve this design's blob SHA from its containing commit; no self-reference.
- **Next gate:** prepare QA assignment for Owner to authorize separately, then independent review of pinned candidate.

## PCM-GOV-AUTHREQ-DES-001-IQA-001 — QA packet and handoffs (2026-11-22)

- **Single common packet:** `reviews/PCM-GOV-AUTHREQ-DES-001_IQA-001_COMMON_PACKET_2026-11-22.md`, READ-ONLY design review, 14 acceptance criteria, 18 design-only cases, exact source paths/blobs and a report contract.
- **Reviewer-specific handoffs:** `handoffs/PCM-GOV-AUTHREQ-DES-001_IQA-001_CHATGPT_READ_ONLY_2026-11-22.md` (QA1 ChatGPT) and `handoffs/PCM-GOV-AUTHREQ-DES-001_IQA-001_GROK_READ_ONLY_2026-11-22.md` (QA2 Grok), both referencing the same packet/candidate and strictly prohibiting reviewer GitHub writes.
- **Candidate under review:** `meta/project-control@7067be93d2ebf0b5ac8622a1e12a797b62973545` / design blob `332ab4813413cc2c317d33c4ed984cb82395dab4`; original proposal blob `bb58d83874f662a4640a303557982d3ff2a1db0f`.
- **Authority:** Owner `GRANTED` to prepare and remit; **not** acceptance of candidate, QA result, main write or new normative version. Source is direct Owner message in PCM-002 chat; external proof limited without message export.
- **Status:** `PACKET PREPARED / EXTERNAL REVIEW DELIVERY PENDING / NO QA VERDICT`; no report is archived yet. Resolve packet and handoff blobs against the containing control commit.

## PCM-GOV-RECOVERY-SOURCE-001 — Project/Library document discovery (2026-11-22)

- **Local guide:** `planning/PCM-GOV-RECOVERY-SOURCE-001_PROJECT_LIBRARY_DISCOVERY_CONTROL_2026-11-22.md` (Owner-authorized as documentary recovery guidance, non-normative for external adopters).
- **Problem addressed:** avoid falsely declaring source absent when it exists in Project files or Library; avoid unnecessary duplicate uploads; preserve search scope, byte integrity and publicability.
- **Evidence:** original QA1 report `PCM-GOV-AUTHREQ-DES-001_IQA-001_CHATGPT_REPORT.md`, existing in user's Library with SHA-256 `e5e8b04d89ce73fa48a5144fa1dde91d983036648d20ef8c4348c7e72979bed7`. This index references the original; it does **not** copy report bytes to the public repo.
- **Future gate:** portable standard proposal/compatibility/QA/Owner adoption are distinct and pending; do not treat local authorization as general normative release.

## PCM-GOV-AUTHREQ-DES-002 / R2 — Candidato correctivo publicado (2026-11-22)

- **Fuente original:** `planning/PCM-GOV-AUTHREQ-DES-002_R2_AUTHORIZATION_GATE_CORRECTIVE_CANDIDATE_2026-11-22.md` (publicado en `meta/project-control` por `PCM-002-AUTHREQ-002 — GRANTED`); **Git blob** `3e817012a1207eec3fe20a058333724b13b20506`, SHA-256 `fcf3acab3927731b61e6c7ca3a8f4ab4ca9b1b0fe27b19a3be152fd369fdfc15`, 23,117 bytes, 221 líneas.
- **Alcance:** archivo nuevo y registro aditivo; R1 blob `332ab4813413cc2c317d33c4ed984cb82395dab4` conservado. No se publican los bytes de los informes externos.
- **F1–F3:** cierre diferido solo por decisión competente; tabla de rechazo/decisión/estado; seguimiento de permisos one-shot y resultado incierto. AR-AC01–14 y AR-T01–18 + AR-N01–06 son cobertura de diseño propuesta, **NO TESTED / NO INDEPENDENT R2 QA**.
- **Estado actual:** `PUBLISHED CANDIDATE / NOT FROZEN AS NORMATIVE CONTROL / NOT QA ACCEPTED`. La cabecera del candidato registra el estado al redactarse; la publicación efectiva debe acreditarse con el commit Git y el readback.
- **Próxima etapa:** propuesta de re-QA focalizada R2 a autorización separada del Owner. Sin escrituras a `main` o `dev/portable`.


---

## CURRENT DOCUMENTARY MAP — PCM-CONTROL-TRUTH-001 / 2026-12-04

**Use actual observed HEADs and pin exact commits.** Authoritative current navigation `routes/PCM-CONTROL_CURRENT_STATE.md`; gap matrix `inventory/PCM-CONTROL-TRUTH-001_GAP_REGISTER_2026-12-04.md`.

| Family | Pinned GitHub locator | Scope and status |
|---|---|---|
| Design vNEXT R1–R7 + IMP-07 | `dev/portable@76f224cdf6d2039cf0cf9c8e4287870758dbe200:planning/vnext/` and `planning/imp07/` | R5 only design-accepted; R6/R7 DESIGN REVISE; old candidates preserved |
| Design R8 | `dev/portable@8c73a14dbe0802e00b87a42e3c1532502c9b279d:planning/vnext/PCM-P1-VNEXT-DES-008_R8_N01_N02_FOCUSED_CORRECTIVE_SPEC_2026-12-04.md`; blob `0370926e36696c520238a1b73e41e122cbeada36` | SHA-256 `f3ae14dd9b43424b9c3d186a274cc677693e5d2a8e57a5f20ba8a508f3b83768`; QA NOT YET REPORTED |
| Independent QA of designs | `meta@a50be35551e5aa87510a141ce8cdc4720e13f6c6:reviews/vnext/` | IQA-001..007 exact reports; IQA-005 PASS, IQA-006/007 REVISE |
| Owner R5 G-C transcription | `meta@a50be35551e5aa87510a141ce8cdc4720e13f6c6:decisions/PCM-P1-VNEXT-G-C_OWNER_DESIGN_ACCEPTANCE_TRANSCRIPTION.md` | secondary evidence of exact design-only acceptance |
| External GitHub-only recovery audit | `meta@320824f81d7ddc89ba4748d9de1b90653c390406:reviews/centralization/` | ChatGPT and Grok original reports, A PASS/B REVISE |
| G-PUB-A publication receipt | `meta@65f9533e5dc49b07b643f8254f4789e7846713f1:operations/PCM-CENTRALIZATION-001_PUBLICATION_RETURN.md` | 18/18 exact byte readback |
| G-PUB-B current recovery R2 | `meta@320824f81d7ddc89ba4748d9de1b90653c390406:routes/PCM-VNEXT_RECOVERY_ENTRYPOINT-R2.md` | route successor to originally stale publication instruction |
| Original IQA-008 handoff | `meta@7f34b2b235b76efffda5c94db18211cd1f5be680:handoffs/PCM-P1-VNEXT-DES-008_IQA-008_READ_ONLY_ASSIGNMENT_2026-12-04.md`, blob `c7057bf05fe95d1bb4526e93d9df420aa6f6c9f4` | **IDENTITY-DEFICIENT / DO NOT USE FOR ROUTING ALONE** |
| Corrected IQA-008 handoff R1 | `handoffs/PCM-P1-VNEXT-DES-008_IQA-008_IDENTITY_CORRECTED_R1_2026-12-04.md` (containing corrective commit) | `PCM-002` → `PCM-IDQA-001`, status ASSIGNED_NOT_STARTED, not dispatched |
| Root state repair / audit | `audits/PCM-CONTROL-TRUTH-001_GOVERNANCE_RECONCILIATION_AUDIT_2026-12-04.md`, `records/instances/PCM-CONTROL-TRUTH-001_INSTANCE_CONTINUITY_AND_IQA008_2026-12-04.md`, `inventory/PCM-CONTROL-TRUTH-001_GAP_REGISTER_2026-12-04.md` | content authored by current coordinator, not independent QA acceptance |
| Local source backlog | SHA-256 inventory in gap register, not exported as part of this control repair | classified prospective metadata; do not assume persistence of isolated local bytes |


## PCM-CONTROL-TRUTH-001 — Publication readback / 2026-12-04

- **Published root reconciliation:** `meta/project-control@6b897e46f4450cfe97b89749bb0697cbccb5f398` (six new control records, eight root/routing updates, zero deletions).
- **Verified:** 14/14 exact Git blobs and unchanged `main` / `dev/portable` at the readback cut.
- **Receipt:** `operations/PCM-CONTROL-TRUTH-001_PUBLICATION_READBACK_2026-12-04.md` in this subsequent governance commit; check its actual Git blob and containing SHA after publication.
- **Status:** CT-01..CT-08 corrected for the observed registry/index deficiency. CT-09..CT-24 remain open/qualified and are not silently accepted.


## PCM-STATE-INTEGRITY-002 — Source-truth reliability / 2026-12-04

- **Portable successor change design:** `dev/portable@91f6171d7c9d9c0eb9d9ab9e45c695c5eead7968:planning/reliability/PCM-STATE-INTEGRITY-002_PORTABLE_SUCCESSOR_CHANGE_PROPOSAL_2026-12-04.md` — blob `8a287d6610b5bb4c97dab06d15fa6a489a572f3e`; 10 proposed rules, 15 nonexecuted acceptance scenarios; **not adopted**.
- **Local governance reliability policy:** `policies/PCM-STATE-INTEGRITY-002_LOCAL_CONTROL_RELIABILITY_POLICY_2026-12-04.md` in this containing control commit; **owner-directed coordinator procedure, not GitHub ruleset or automation**.
- **Chat/instance evidence census:** `audits/PCM-STATE-INTEGRITY-002_ISOLATION_AND_CHAT_CENSUS_2026-12-04.md`, classify chat counts as unknown unless verifiable. No external-chat active-count claim.
- **Current handoff:** corrected `PCM-IDQA-001 / IQA-008` registered and owner-copy instruction supplied in originating conversation; **not yet dispatched, no reviewer ACK**.
- **Technical enforcement:** `OPEN / NOT IMPLEMENTED`; required CI check/ruleset update not made. Do not elevate policy to tested control.


## PCM-STATE-INTEGRITY-002 — Published control readback

- Exact publication/readback receipt: `operations/PCM-STATE-INTEGRITY-002_PUBLICATION_READBACK_2026-12-04.md` (resolve at this containing control revision). It attests two conditional commits and 9/9 blob readback. **No technical required-check enforcement** is claimed.


---

## ENF-002 — Evidencia, QA técnica e identidad nueva / 2026-12-04

| Objeto | Fuente congelada | Estado |
|---|---|---|
| ENF-001 código | `dev/portable@31c78939da93fc512880cf332e15ed9b0917e733` | exact implementation; `tools/pcm_integrity.py` blob `fb7a3a5000bca2dde10aee798cbef4c6b0b0d52f` |
| Esquema ENF-001 | mismo commit `contracts/pcm-integrity-v1.schema.json` blob `313882def196b6b51cab71e57b59591b3c8e0b16` | experimental JSON schema |
| Tests ENF-001 | mismo commit `tests/test_pcm_integrity.py` blob `3320a58422a0cc8b30ed933f1264d264be35e46a` | 23 local tests asserted in original receipt |
| CI developmental | mismo commit workflow blob `4271284e2dfcf5fe0d5bf292cfa2f1c8aaabca05`; run `47313745092` | GitHub action `completed/success`; not required on meta |
| Technical receipt | `dev/portable@a4db7829ad4851bf43752643ac6042f3b0fc25b3:evidence/PCM-ENF-001_GITHUB_CI_AND_PUBLICATION_RECEIPT_2026-12-04.md` blob `3e911b60a9d9e83b904a427cb4561acf46190661` | exact source, no QA acceptance |
| ENF-002 grant | `decisions/PCM-STATE-INTEGRITY-002_ENF-002_OWNER_GRANT_TRANSCRIPTION_2026-12-04.md` | secondary Owner-message transcription |
| ENF-002 verification | `operations/PCM-STATE-INTEGRITY-002_ENF-002_ENF-001_READBACK_AND_GATES_2026-12-04.md` | coordinator technical readback, not independent QA |
| Technical QA recipient | `records/instances/PCM-STATE-INTEGRITY-002_ENF-002_PCM-TQA-001_FIRST_ASSIGNMENT_2026-12-04.md`; `INSTANCE_REGISTRY.md` | `PCM-TQA-001 ASSIGNED_NOT_STARTED` |
| Technical QA handoff | `handoffs/PCM-STATE-INTEGRITY-002_ENF-001_IQA-001_PCM-TQA-001_READ_ONLY_2026-12-04.md` | prepared, Owner-mediated delivery, not yet dispatched |
| R8 IQA-008 incoming text | Owner-conversation original not yet published | `REPORTED DESIGN PASS`, not archived/accepted by this operation |

All new ENF-002 meta paths above are resolved at the **single containing governance commit**, which must be read back after a conditional branch update. No false inference of a required GitHub status check or acceptance of the technical candidate.


---

## PCM-CONTINUITY-003 — Presaturation evidence map / 2026-12-05

| Evidence | Path / exact identity | State |
|---|---|---|
| Owner corrective directive | `decisions/PCM-CONTINUITY-003_OWNER_CORRECTION_AND_PRESATURATION_DIRECTIVE_2026-12-05.md` | SECONDARY_ATTRIBUTED externally |
| ENF old handoff | `meta@a42668bee4ffbeba9b973c85d3ce43443fe2af09:handoffs/PCM-STATE-INTEGRITY-002_ENF-001_IQA-001_PCM-TQA-001_READ_ONLY_2026-12-04.md` blob `a9ad715d64dd3c6cecbe5cd9fc27d9b8df46baec` | HISTORICAL contradictory intake, superseded operationally |
| ENF operative intake R2 | `handoffs/PCM-STATE-INTEGRITY-002_ENF-001_IQA-001_PCM-TQA-001_INTAKE_CORRECTION_R2_2026-12-05.md` | corrected provisional ACK/actor limits, no QA verdict |
| TQA forwarded ACK | `records/instances/PCM-TQA-001_OWNER_FORWARDED_ACK_RECEIPT_2026-12-05.md` | ACK_REPORTED_OWNER_FORWARDED; actor not verified |
| **IQA-008 original report** | `reviews/vnext/PCM-P1-VNEXT-DES-008_IQA-008_INDEPENDENT_REPORT.md` blob `6061e0316e6f66845f426a7ded135c14951e5910`, SHA-256 `af31b08905261de9934084daaf5dbd77d118fb209c2ed8c2c776eaba2fc60578`, 34,078 B | reported DESIGN PASS on R8, not Owner accepted |
| Chat loss audit | `audits/PCM-002_CONTEXT_LOSS_RISK_AUDIT_2026-12-05.md` | self-audit, 174 prepublication Git paths at cut |
| Chat loss gap matrix | `inventory/PCM-002_CONTEXT_LOSS_GAP_MATRIX_2026-12-05.md` | 24 entries with grades and next owners |
| Durable checkpoint | `operations/PCM-002_PRESATURATION_RECOVERY_CHECKPOINT_2026-12-05.md` | read-only future recovery entry |
| Standby identity/handoff | `records/instances/PCM-003_STANDBY_REGISTRATION_2026-12-05.md`; `handoffs/PCM-003_STANDBY_RECOVERY_HANDOFF_2026-12-05.md` | reserved/not active; Owner must route |
| Historical docs held outside public Git | earlier Grok CAL-002, restricted P0 custody originals, chat transcript | NOT ASSUMED PORTABLE, classifications pending |

These new current-control documents resolve at this publication's **containing Git commit**; verify actual blob/parent/readback rather than inventing SHA before the commit exists.


### PCM-CONTINUITY-003 — Published verification and direct Owner transport / 2026-12-05

- `operations/PCM-002_PRESATURATION_PUBLICATION_READBACK_2026-12-05.md`: exact parent `a42668bee4ffbeba9b973c85d3ce43443fe2af09`, committed `91a6c2b8b3ebda05e7054caa7b390bccd9e469f6`, 18/18 target blob readback, no main/dev change.
- `handoffs/PCM-CONTINUITY-003_COPY_READY_DISPATCH_SCRIPTS_2026-12-05.md`: actual text prompts for PCM-TQA-001 corrected R2 continuation and PCM-003 **read-only** recovery rehearsal. Published Owner transport scripts, **not evidence that another chat received them**.
- **Remaining open:** TQA effective QA and actor conflicts, independent recovery rehearsal, full original chat preservation, ENF-001 installed enforcement, and Owner dispositions for R8/IMP-07.


---

## CURRENT OPERATIVE OVERRIDE — PCM-003-AUTHREQ-001 / 2026-12-05

Effective at the containing published and read-back revision; prior dated states are historical. Direct Owner granted bounded emergency succession and recovery. PCM-003 is ACTIVE_BOUNDED_RECOVERY_COORDINATOR; PCM-002 is INACTIVE_PREDECESSOR / OWNER_REPORTED_UNAVAILABLE. No predecessor ACK required. Actor/account isolation NOT_VERIFIED. Outstanding returns route Owner → PCM-003. Frozen sources and reserved product/policy/permission/acceptance/integration/release decisions remain unchanged.
| Artifact | Path | State |
|---|---|---|
| Owner grant | [grant](decisions/PCM-003-AUTHREQ-001_OWNER_GRANT_2026-12-05.md) | GRANTED, attributed |
| Succession/identity event | [instance event](records/instances/PCM-003_SUCCESSION_AND_PCM-REC-001_ASSIGNMENT_2026-12-05.md) | Effective upon publication/readback |
| Recovery checkpoint | [checkpoint](operations/PCM-003_EMERGENCY_SUCCESSION_CHECKPOINT_2026-12-05.md) | Current recovery |
| PCM-RECOVERY-004 | [assignment](handoffs/PCM-RECOVERY-004_PCM-REC-001_READ_ONLY_2026-12-05.md) | Registered, dispatch pending |

All exact objects resolve at containing commit. No pre-claimed receipt.


---

## PCM-003 — return receipt / 2026-12-05

Latest delta to emergency succession; previous projections historical for affected items. PCM-003 remains active bounded coordinator. RECOVERY-004 REPORT_RECEIVED / ORIGINALS_LOCATED / REVIEW_PENDING; ENF-001 IQA-001 REPORT_RECOVERED / ORIGINAL_HASH_VERIFIED / TECHNICAL_REVISE_REPORTED / OWNER_DISPOSITION_PENDING; ENF remains NOT_ENFORCED. No acceptance, product authorization or full historical recovery implied.
[Return receipt](operations/PCM-003_RECOVERY-004_AND_ENF-001_RETURN_RECEIPT_2026-12-05.md) contains exact names, sizes and SHA-256 of two recovery report files and technical QA original, held privately. [Return envelope R1 draft](proposals/PCM-RETURN-001_MINIMUM_RETURN_ENVELOPE_DRAFT-R1_2026-12-05.md) is an unadopted local pilot proposal. No private source bytes or locators published.


---

## PCM-003-STRATEGY-002 — 2026-12-05

Owner direction: master develops the portable product; local control governs development, not substitutes for it. One bidirectional transfer protocol, not separate dispatch/return formats. Git-backed non-authoritative artifact deposits by assignment as normal path; promote relevant evidence/decisions to local control; classify public vs restricted. Extract useful adopter improvements into portable product. Ordinary authorized Git work and proportional QA; no universal physical-isolation blocker. PCM-RETURN-001 separate-envelope direction superseded, original preserved. Proposed product/staging grant PCM-003-AUTHREQ-002 pending; no new branch or product write authorized by recording this direction.
[PCM-003-STRATEGY-002](decisions/PCM-003-STRATEGY-002_OWNER_PORTABLE_PRODUCT_AND_UNIFIED_TRANSFER_2026-12-05.md) contains Owner direction, verified Bot MO-SHI source pin and proposed next executable development scope. Historical PCM-RETURN-001 remains immutable, separate design superseded.


---

## PCM-003-AUTHREQ-002 — GRANTED / 2026-12-05

Owner granted combined artifact-store creation, bounded recurring public deposits, portable development and tests. Main accepts usable incremental candidates, not only an all-features final product; exact candidate acceptance and integration remain separate. [Grant](decisions/PCM-003-AUTHREQ-002_OWNER_GRANT_2026-12-05.md). Next: initialize artifact ref, prepare first product increment, register developer as needed, verify and record results. No main or cross-project changes.


---

## PCM-DEV-INCREMENT-001 / PCM-DEV-002 — 2026-12-05

AUTHREQ-002 GRANTED. Artifact store initialized and first public synthetic deposit verified at ae4a77f6a010860e865688fae044bf84316ab2f5. Dev partial product increment 0c7936bc0e4f5f7aa3fd41c7699acbec3ee1ba8e: five new files, 12/12 author-side structural tests; not complete bootstrap, no acceptance. Main unchanged. PCM-DEV-001 / PORTABLE_DEVELOPER / PCM-DEV-002 REGISTERED_AWAITING_DISPATCH, bounded development and artifact deposit under grant, no main/meta-control writes. PCM-003 remains coordinator, not independent QA of own increment. Next: Owner dispatch to developer, usable package, then independent QA and exact Owner integration disposition. No wait for all improvements. [Receipt](operations/PCM-DEV-INCREMENT-001_PUBLICATION_RECEIPT_2026-12-05.md); [assignment](handoffs/PCM-DEV-002_PCM-DEV-001_PORTABLE_MVP_2026-12-05.md).


---

## PCM-DEV-002 return / PCM-DEV-002-IQA-001 — 2026-12-05

Unified transfer PCM-DEV-002-T03 RECEIVED; evidence and ZIP intake integrity VERIFIED (8/8 evidence manifest, 15/15 ZIP payload hashes). Source S e056e2dc33435eb14981f57c0d19faeae01de85d, distribution D 43ec0c0ea6e3b39b86bbd2c2c3b8799b1d687740, artifact deposit 62924aed9283d323adf3139bbf0a4da44dd4c75c. 53/53 author tests and fixture/reproducibility reported, independent QA pending. No acceptance, integration or release. PCM-DEV-001 REPORT_RECEIVED / QA_PENDING; PCM-PQA-001 / INDEPENDENT_PORTABLE_QA / PCM-DEV-002-IQA-001 REGISTERED_AWAITING_DISPATCH, read-only product/control, local synthetic tests, bounded classified public artifact deposits only. Functional independence/conflict declaration required. PCM-003 remains coordinator. Main unchanged. Next: Owner dispatches QA; PCM-003 verifies result and presents exact usable increment for Owner decision, with release scope isolated from unrelated dev experiments. [Receipt](operations/PCM-DEV-002_RETURN_RECEIPT_2026-12-05.md) pins the original developer evidence and ZIP. [QA assignment](handoffs/PCM-DEV-002-IQA-001_PCM-PQA-001_BOOTSTRAP_MVP_2026-12-05.md) is the operative transfer contract.


---

## PCM-DEV-002-IQA-001 / PCM-DEV-003 — 2026-12-06

QA report at be41e2d5d219bf7ca4687cf9a65aecda403c7333, complete QA envelope at 39053deab7aa12f46d8aab5d9a5207011316f65f; receiver-captured earlier developer T03 at 1359c7609c5afd43b6b7b904e6cc1ff14b269a80, exact field transcription not original sender bytes. Receipt and corrective assignment indexed below. [Receipt](operations/PCM-DEV-002-IQA-001_RETURN_RECEIPT_2026-12-06.md); [assignment](handoffs/PCM-DEV-003_PCM-DEV-001_FOCUSED_TRANSFER_REMEDIATION_2026-12-06.md).


---

## PCM-DEV-003 return / PCM-DEV-003-IQA-001 — 2026-12-06

D2 3c57bde293d4805cd296484a8854541ec49ba477; S2 4730706063f4cffbb9c155fd0cfc16c37102c992. REPORT_RECEIVED / INTEGRITY_PASS / READY_FOR_FOCUSED_RE_QA. Six paths within scope, 9/9 evidence hashes and ZIP digest verified, full REPORT retained. Author 19/19 targeted, 57/57 regression, two identical builds and replay reported. PQA-01/02 correction delivered; independent closure pending. Prior D REVISE preserved, D2 NOT_ACCEPTED. PCM-DEV-001 delivery received; PCM-PQA-001 reused for PCM-DEV-003-IQA-001 REGISTERED_AWAITING_DISPATCH, read-only product/control, local tests and add-only public evidence only. No new implementation order. Next: focused re-QA, then Owner exact candidate/version/integration decision. Main unchanged. [Receipt](operations/PCM-DEV-003_RETURN_RECEIPT_2026-12-06.md); [assignment](handoffs/PCM-DEV-003-IQA-001_PCM-PQA-001_FOCUSED_REQA_2026-12-06.md).


---

## PCM-DEV-003-IQA-001 PASS / PCM-003-AUTHREQ-003 — 2026-12-09

QA report c54610873e3ef993b1d023149403d75c79ef727d blob aa3cd2a50856c5b9f9a77da7b623ae846b79deff; full envelope 83c1742e382f6d2035818d7e59685e3c47a885f4 blob 563c303aebb8513f69a16f4b44b8cff37243faf4. ACK exact pin in receipt. Proposal fixes 20-path D2 perimeter. [Receipt](operations/PCM-DEV-003-IQA-001_PASS_RECEIPT_2026-12-09.md); [proposal](proposals/PCM-003-AUTHREQ-003_MVP_ACCEPTANCE_AND_RELEASE_PREPARATION_2026-12-09.md).


---

## PCM-REL-001 — 2026-12-09

release/bootstrap-v2.0.0 created from exact main 6d6f3639bc0cb84bc76845ad66f859e3fa1117bb, readback verified, no product content yet. PCM-DEV-001 / PORTABLE_DEVELOPER / PCM-REL-001 REGISTERED_AWAITING_DISPATCH under AUTHREQ-003; version preparation only. D2 Owner accepted; RS/RD and independent QA pending. Main unchanged, integration/release NOT_AUTHORIZED. [Genesis receipt](operations/PCM-REL-001_BRANCH_GENESIS_RECEIPT_2026-12-09.md); [assignment](handoffs/PCM-REL-001_PCM-DEV-001_BOOTSTRAP_V2_PREPARATION_2026-12-09.md).


---

## PCM-REL-001 return / PCM-REL-001-IQA-001 — 2026-12-09

Versioned RD 50d388d978cdf281154afe46add597196e29a1ca, RS ff32d1bde7627885759cf907ede753dbbafcf00b; REPORT_RECEIVED / INTEGRITY_PASS / READY_FOR_INDEPENDENT_QA, 21/21 paths and 11/11 evidence hashes verified; ZIP digest checked. Author 34/34 RS and RD and two builds reported. D2 remains Owner ACCEPTED; RD NOT_ACCEPTED. PCM-DEV-001 delivery received, PCM-PQA-001 / PCM-REL-001-IQA-001 REGISTERED_AWAITING_DISPATCH, focused independent QA/local tests/public evidence only. Main unchanged; permissions/protections unchanged, reviewer unresolved, integration/release NOT_AUTHORIZED. Next: dispatch QA then Owner disposition of exact RD and integration route. [Receipt](operations/PCM-REL-001_RETURN_RECEIPT_2026-12-09.md); [assignment](handoffs/PCM-REL-001-IQA-001_PCM-PQA-001_VERSIONED_CANDIDATE_QA_2026-12-09.md).


---

## PCM-REL-001-IQA-001 PASS / PCM-003-AUTHREQ-004 — 2026-12-09

QA report a661460851d8613c055cabf566403e083b98d0bf blob ff660e3a5e3a529423b0bf30c2a9c0ae4be83d1e; full REPORT e966237ef214d7c5def3880557791797d8c5ae6b blob 90c689fe1bad671fc9760daf9c3852bc63354805; ACK and exact release identity in receipt. [Receipt](operations/PCM-REL-001-IQA-001_PASS_RECEIPT_2026-12-09.md); [proposal](proposals/PCM-003-AUTHREQ-004_VERSIONED_CANDIDATE_ACCEPTANCE_2026-12-09.md).


---

## PCM-003-BOOTSTRAP-DIRECTION-003 / AUTHREQ-005 — 2026-12-12

Owner confirms D01–D08, one modular self-contained transport-neutral product, main finished product only, useful validated operational tools allowed, development-only tests/build tools and nested ZIP excluded. Coordinator selects A INITIALIZE / B ADOPT / C MIGRATE (shared protocol), unresolved route safe diagnosis only. RD 50d388d978cdf281154afe46add597196e29a1ca historical technical PASS preserved but DESIGN_REVISE / OWNER_ACCEPTANCE_WITHHELD; AUTHREQ-004 HOLD pending corrected candidate; D2 prior acceptance preserved. AUTHREQ-005 proposed bounded correction, not granted; no product work ordered yet. Main unchanged, AUTHREQ-003 C HOLD permissions/protections and integration/release not authorized. [Direction](decisions/PCM-003-BOOTSTRAP-DIRECTION-003_OWNER_ARCHITECTURE_CLARIFICATION_2026-12-12.md); [proposal](proposals/PCM-003-AUTHREQ-005_BOOTSTRAP_PRODUCT_BOUNDARY_AND_ENTRY_ROUTES_2026-12-12.md).


---

## PCM-003-AUTHREQ-005 GRANTED / PCM-REL-002 — 2026-12-13

Owner GRANTED exact proposal @ d178b2a20ea2f5b2bd57da862164f8087dc94e2a, blob 15bd813d327e470ee81f21ed0c6a44555ff114c8. PCM-DEV-001 / PORTABLE_DEVELOPER / PCM-REL-002 REGISTERED_AWAITING_DISPATCH. Correct existing release candidate 50d388d978cdf281154afe46add597196e29a1ca to 17-file transport-neutral modular product, A INITIALIZE/B ADOPT/C MIGRATE; focused tests outside product, existing roles, no new branches. Prior RD technical PASS preserved, DESIGN_REVISE / acceptance withheld, AUTHREQ-004 HOLD; D2 prior acceptance preserved. Next: canonical dispatch and durable ACK, bounded successor, independent QA, Owner file audit. Main unchanged, AUTHREQ-003 C HOLD; PR/integration/release/permissions not authorized. [Grant](decisions/PCM-003-AUTHREQ-005_OWNER_GRANT_2026-12-13.md); [assignment](handoffs/PCM-REL-002_PCM-DEV-001_PRODUCT_BOUNDARY_ENTRY_ROUTES_2026-12-13.md).


---

## PCM-REL-002 return / PCM-REL-002-IQA-001 — 2026-12-13

Successor 32b3ea0d2752c34b06df84f384b7028d0294b2e6, tree 71e68141eee1077514a43fd9ab9ee231dce59cb3: REPORT_RECEIVED / INTEGRITY_PASS / READY_FOR_INDEPENDENT_QA. 17/17 paths, 15/15 product hashes, 10/10 evidence hashes, 9 unchanged blobs; author 19/19 transfer, 19/19 synthetic scenarios, 3/3 local Git checks and three delivery forms reported. No optional dev commit. PCM-DEV-001 delivery received; PCM-PQA-001 / PCM-REL-002-IQA-001 REGISTERED_AWAITING_DISPATCH, focused QA, read-only product/control, local tests and add-only public evidence. Successor NOT_ACCEPTED; prior RD historical PASS/DESIGN_REVISE, D2 historical acceptance preserved. Owner file audit after QA. Main unchanged; AUTHREQ-003 C HOLD; no PR/integration/release/permission changes. [Receipt](operations/PCM-REL-002_RETURN_RECEIPT_2026-12-13.md); [assignment](handoffs/PCM-REL-002-IQA-001_PCM-PQA-001_PRODUCT_BOUNDARY_ENTRY_ROUTES_QA_2026-12-13.md).


---

## PCM-REL-002-IQA-001 REVISE / AUTHREQ-006 — 2026-12-13

Exact successor 32b3ea0d2752c34b06df84f384b7028d0294b2e6: REVISE accepted as independent disposition, F01/F02 OPEN, NOT_ACCEPTED. 12/12 QA evidence hashes verified, full REPORT 32f024f18954a1f37e8f0cfce9ff1dd08958d716, QA af7070930f232f0a455296ea065f99bf8fd1b62b; perimeter/transport/invariants/19 regressions/local Git PASS preserved. PCM-PQA-001 delivery received; no new assignment. F01 guide/return mismatch for no adoption, limited use, same-pin recovery; F02 manual classification incomplete. Coordinator AC matrix omission acknowledged, canonical mapping pinned in proposal. AUTHREQ-006 PROPOSED (not granted), three-path correction only: START_HERE, BOOTSTRAP_RETURN, MANIFEST, same tree inventory, new exact successor on existing release branch. No product writes ordered. Main/dev unchanged, AUTHREQ-003 C HOLD; Owner audit/acceptance after focused re-QA. [Receipt](operations/PCM-REL-002-IQA-001_REVISE_RECEIPT_2026-12-13.md); [proposal](proposals/PCM-003-AUTHREQ-006_FOCUSED_RETURN_AND_MANUAL_CLASSIFICATION_2026-12-13.md).


---

## PCM-003-AUTHREQ-006 GRANTED / PCM-REL-003 — 2026-12-13

Owner GRANTED exact proposal @ fb7f16179b0b47e6c959f48f3e15cfb70e5f87b2, blob cf24ffafb24c07b3174be659482bb8006969f10e. PCM-DEV-001 / PORTABLE_DEVELOPER / PCM-REL-003 REGISTERED_AWAITING_DISPATCH. F01/F02 only, exact successor from 32b3ea0d2752c34b06df84f384b7028d0294b2e6, 3 modified paths (guide/return/manifest), 14 identical, 17 final; no dev writes. Prior QA REVISE and positives retained, successor NOT_ACCEPTED. Next canonical dispatch, durable ACK, bounded correction, focused independent re-QA, Owner file audit/acceptance. AUTHREQ-003 C HOLD; main/dev unchanged; no PR/integration/release/permissions/adopter changes. [Grant](decisions/PCM-003-AUTHREQ-006_OWNER_GRANT_2026-12-13.md); [assignment](handoffs/PCM-REL-003_PCM-DEV-001_FOCUSED_F01_F02_REMEDIATION_2026-12-13.md).


---

## PCM-REL-003 return / PCM-REL-003-IQA-001 — 2026-12-14 UTC

Successor 7d7365d93a396aa2cd10b5941da4149d8a3f6de5, tree 8d178111845c062db7fc80412e86c55145db7af0, parent 32b3ea0d2752c34b06df84f384b7028d0294b2e6: REPORT_RECEIVED / INTEGRITY_PASS / READY_FOR_FOCUSED_RE_QA. 17/17 paths, 3 permitted modifications, 14 unchanged, 15/15 product hashes, 9/9 results and 3/3 intake hashes; author 12/12 outcomes, 7/7 classifications, 4/4 custody/tool and 19/19 transfer regressions reported. F01/F02 pending independent closure. PCM-DEV-001 delivery received; PCM-PQA-001 / PCM-REL-003-IQA-001 REGISTERED_AWAITING_DISPATCH; read-only product/control, local tests, add-only public evidence. Prior PASS preserved, successor NOT_ACCEPTED; Owner audit/acceptance after re-QA. Main/dev unchanged, AUTHREQ-003 C HOLD; no PR/integration/release/permission changes. [Receipt](operations/PCM-REL-003_RETURN_RECEIPT_2026-12-14.md); [assignment](handoffs/PCM-REL-003-IQA-001_PCM-PQA-001_FOCUSED_F01_F02_REQA_2026-12-14.md).


---

## PCM-REL-003-IQA-001 PASS / AUTHREQ-007 — 2026-12-14 UTC

Exact successor 7d7365d93a396aa2cd10b5941da4149d8a3f6de5, tree 8d178111845c062db7fc80412e86c55145db7af0: INDEPENDENT_TECHNICAL_PASS / F01 CLOSED / F02 CLOSED / OWNER_ACCEPTANCE_PENDING. 12/12 canonical AC, 10/10 QA evidence hashes verified, full REPORT 8b342833fef265497e03edc265e8def6dade33c2; QA 9d9a1c104aa39851945d982426f44126e8d63fd2. PQA-01/02 remain closed. PCM-PQA-001 report received, no new assignment or product work. AUTHREQ-007 PROPOSED for Owner direct file audit and exact candidate acceptance only. Earlier RD proposal held; historical QA/acceptance preserved. Main/dev unchanged, AUTHREQ-003 C HOLD; integration/release/permissions/adoption not authorized, reviewer eligibility NOT_ESTABLISHED. [Receipt](operations/PCM-REL-003-IQA-001_PASS_RECEIPT_2026-12-14.md); [proposal](proposals/PCM-003-AUTHREQ-007_OWNER_AUDIT_AND_EXACT_CANDIDATE_ACCEPTANCE_2026-12-14.md).


---

## PCM-003-AUTHREQ-007 ACCEPT / AUTHREQ-008 PROPOSED — 2026-12-18 (Owner local date)

Owner reports direct Bootstrap 2.0 review, working, no discrepancies/problems; ACCEPT exact 7d7365d93a396aa2cd10b5941da4149d8a3f6de5, tree 8d178111845c062db7fc80412e86c55145db7af0, 17 paths. Independent technical PASS; F01/F02 and PQA-01/02 CLOSED. AUTHREQ-007 acceptance only; AUTHREQ-004 held historical RD superseded for acceptance consideration, older records preserved. Owner favors proceeding toward integration and simulation; exact integration route remains reserved. Live main 6d6f3639bc0cb84bc76845ad66f859e3fa1117bb, release candidate and dev 3c57bde293d4805cd296484a8854541ec49ba477 unchanged; no open PR/release and v2.0.0 tag not found. R-MAIN active, PR with >=1 approval, squash/rebase, no bypass; known secondary permission read, eligible reviewer NOT_ESTABLISHED. AUTHREQ-003 C HOLD (permission changes and integration/release not authorized under 007). AUTHREQ-008 PROPOSED: conditional PR/integration, separate tag/release and isolated local operational pilot; no product changes or new execution assignment. Next: Owner confirms bounded route and identifies eligible independent reviewer; prepare pilot cases without execution. [Acceptance](decisions/PCM-003-AUTHREQ-007_OWNER_ACCEPTANCE_2026-12-18.md); [Proposal](proposals/PCM-003-AUTHREQ-008_INTEGRATION_AND_CONTROLLED_PILOT_2026-12-18.md).


---

## PCM-003-AUTHREQ-008 A GRANTED / PCM-REL-004-INT-001 — 2026-12-18

Owner instructs immediate delegated integration into main. A GRANTED exact 7d7365d93a396aa2cd10b5941da4149d8a3f6de5, tree 8d178111845c062db7fc80412e86c55145db7af0; target main 6d6f3639bc0cb84bc76845ad66f859e3fa1117bb; one PR and conditional squash merge subject to unchanged refs and real R-MAIN approval/checks, no bypass. Owner is acceptance authority; independent technical QA already PASS, no additional human audit required (§4 logical separation). Prior overly broad reviewer wording superseded prospectively; actual GitHub approver eligibility depends on PR authorship. PCM-INT-001 / INTEGRATION_EXECUTOR / PCM-REL-004-INT-001 REGISTERED_FOR_DISPATCH, bounded; no physical identity claim. B (tag/release) and C (simulation) not granted; HOLD permissions/protections and external adoption unchanged. No PR/merge yet at intake. Next: delegate preflight, durable ACK, PR, readback, merge only if all gates satisfied, return. [Grant](decisions/PCM-003-AUTHREQ-008_A_OWNER_GRANT_AND_REVIEWER_CLARIFICATION_2026-12-18.md); [Assignment](handoffs/PCM-REL-004-INT-001_PCM-INT-001_PROTECTED_INTEGRATION_2026-12-18.md).


---

## PCM-REL-004-INT-001 return / AUTHREQ-009 PROPOSED — 2026-12-18

PCM-INT-001 report received, durable ACK 1d76d78fb0ee32c452767670f49bdddefd65e844 blob 9f82947a030598ff2da5d1f303bb338f2f1c06ef. PR #1 OPEN (actual author KhaosMagnus OWNER), base 6d6f3639bc0cb84bc76845ad66f859e3fa1117bb, head 7d7365d93a396aa2cd10b5941da4149d8a3f6de5; 17/17 exact PR path/blob readback, mergeable=true, mergeable_state=blocked, reviews=[]; main unchanged. BLOCKED_AT_PLATFORM_REVIEW_GATE, no merge attempted, no permission/protection changes, no new QA. Owner ACCEPT and QA PASS remain effective. AUTHREQ-009 PROPOSED to reconcile local single-Owner rule or eligible distinct actor, no change granted yet. AUTHREQ-008 A scoped grant retained, B/C not granted. Next Owner decision; after recorded resolution revalidate/re-delegate exact PR. [Receipt](operations/PCM-REL-004-INT-001_PR1_BLOCKED_RECEIPT_2026-12-18.md); [Proposal](proposals/PCM-003-AUTHREQ-009_SINGLE_OWNER_GITHUB_PR_POLICY_2026-12-18.md).


---

## PCM-003-AUTHREQ-009 GRANTED — 2026-12-18

Owner GRANTED Option A local single-Owner policy scope: in R-MAIN 27709862 reduce only required_approving_review_count 1→0, no other changes, permanent policy adaptation; preserve all other protections/permissions. QA and recorded Owner acceptance/integration remain separate control gates, platform no longer enforces review; no new human QA. Policy application PENDING / NOT VERIFIED, PR #1 BLOCKED at intake. AUTHREQ-008 A specific integration remains authorized only after valid policy application and preflight, B/C not granted. Next: verify observable access, apply via authorized supported interface/Owner UI, verify exact rule and protected state, then resume PCM-INT-001 exact PR integration. [Grant](decisions/PCM-003-AUTHREQ-009_OWNER_GRANT_SINGLE_OWNER_GITHUB_PR_POLICY_2026-12-18.md).


---

## PCM-003-AUTHREQ-009 APPLIED_VERIFIED / PCM-REL-004-INT-002 — 2026-12-18

R-MAIN 27709862 exact authorized required_approving_review_count 1→0, rest unchanged except timestamp; active PR, linear history, no deletion/force, squash/rebase, no bypass. Other rulesets identical. Direct collaborators UI 0 (not comprehensive installed integration audit). QA and Owner acceptance/integration remain distinct, governance-only control (not GitHub auto-enforced). PR #1 OPEN/CLEAN, exact main 6d6f3639bc0cb84bc76845ad66f859e3fa1117bb, candidate 7d7365d93a396aa2cd10b5941da4149d8a3f6de5, tree 8d178111845c062db7fc80412e86c55145db7af0; refs unchanged. AUTHREQ-008 A continues; PCM-INT-001 / PCM-REL-004-INT-002 REGISTERED_FOR_DISPATCH for exact squash and post-readback; no new PR, no tag/release/pilot/other policy or permission change. [Policy readback](operations/PCM-003-AUTHREQ-009_RMAIN_POLICY_READBACK_2026-12-18.md); [Continuation](handoffs/PCM-REL-004-INT-002_PCM-INT-001_PR1_RESUME_2026-12-18.md).


---

## PCM-REL-004-INT-002 PASS / AUTHREQ-008 A CLOSED — 2026-12-18

PR #1 CLOSED/MERGED via protected squash; live main 29fe93a8783dbf5b0539650fc3cf4fd3765f4320, sole parent 6d6f3639bc0cb84bc76845ad66f859e3fa1117bb; exact accepted tree 8d178111845c062db7fc80412e86c55145db7af0, 17/17 path/mode/blob, 15/15 actual post-merge manifest SHA-256 verified independently by integrator and PCM-003. Source release 7d7365d93a396aa2cd10b5941da4149d8a3f6de5 and dev 3c57bde293d4805cd296484a8854541ec49ba477 unchanged. AUTHREQ-009 APPLIED_VERIFIED/CLOSED, all rulesets unchanged from policy readback; no additional permission/protection change. PCM-INT-001 / PCM-REL-004-INT-002 REPORT_RECEIVED / VERIFIED_PASS / CLOSED; T03 canonical 008ccb54f59b6557cf1704aacb9c3430461ef8de, report 88873da533de9c720a989e4ddcd8f80c851e6733; previous blocked route superseded prospectively. Bootstrap 2.0.0 integrated, NOT formally tagged/released or adopted. AUTHREQ-008 B/C not granted; next Owner disposition of release and isolated operational simulation. [Receipt](operations/PCM-REL-004-INT-002_MAIN_INTEGRATION_PASS_RECEIPT_2026-12-18.md).


---

## PCM-003-AUTHREQ-008 B/C GRANTED — 2026-12-18

Owner directed advance after recommendation of B formal v2.0.0 release and C isolated operational simulation. Recorded bounded B/C grant; exact main 29fe93a8783dbf5b0539650fc3cf4fd3765f4320, tree 8d178111845c062db7fc80412e86c55145db7af0; A integrated/closed. B tag/release only on exact main, GitHub native archive, verification required; C PCM-PILOT-001 local synthetic fixtures/report, no actual adopter or new independent QA, no product edits. Both pending execution as of intake; no access/rules changes. [Grant](decisions/PCM-003-AUTHREQ-008_BC_OWNER_GRANT_RELEASE_AND_PILOT_2026-12-18.md); [Pilot plan](operations/PCM-PILOT-001_SYNTHETIC_OPERATIONAL_TEST_PLAN_2026-12-18.md).


---

## AUTHREQ-008 C CLOSED / B BLOCKED — 2026-12-18

PCM-PILOT-001 bounded synthetic rehearsal P01–P07 PASS, evidence read back 4/4 at 3e667b85115ab92131099223274b95c1bf805fd4 report blob 7cdc057b03a66aadce276439be2ca703992436dc. Not independent QA, not adopter conformity or real E2E. C execution closed for approved scope; no actual adoption. B remains GRANTED/BLOCKED (publication interface safety review rejected browser operation; no tag/release observed on readback). Do not bypass or retry blindly. main 29fe93a8783dbf5b0539650fc3cf4fd3765f4320 and tree 8d178111845c062db7fc80412e86c55145db7af0 unchanged, candidate and dev refs unchanged. No new permission, product or adopter changes. Proposed next: resolve authorized stable release publication and verify pinned tag/release; then Owner selects one bounded actual adopter pilot. See [receipt](operations/PCM-PILOT-001_RESULT_AND_RELEASE_BLOCKER_2026-12-18.md) and [report](https://github.com/KhaosMagnus/Project-Control/blob/3e667b85115ab92131099223274b95c1bf805fd4/PCM-PILOT-001/results/REPORT.md).


---

## PCM-GOV-AUTHREQ-INC-001 — OPEN / AUTHREQ-008 B/C attribution clarification — 2026-12-18

Owner challenged ambiguous browser authorization request. Existing pinned Bootstrap template has eleven required request fields and protocol requires exact authority/STOP ambiguity. Historical R2 AR-T08 anticipated the behavior (historical proposed, no implied adoption). Confirmed application nonconformity; no demonstrated product content defect. Prior B/C record preserved, its collective interpretation requires clarification. B unexecuted and blocked (authority clarification and publication capability), no tag or release observed; C completed synthetic execution preserved, historical intent pending clarification, no replay; A separate integrated closure unchanged. [Incident](operations/PCM-GOV-AUTHREQ-INC-001_OWNER_OBSERVATION_AND_RECONCILIATION_2026-12-18.md); [explicit clarification](proposals/PCM-003-AUTHREQ-008_BC_CLARIFICATION_001_2026-12-18.md). No new release or product authority and no automatic policy adoption.


---

## PCM-003-AUTHREQ-008-CLAR-001 — DECIDED — 2026-12-18

Owner explicit separate response B GRANTED / C CONFIRM PRIOR INTENT. B exact stable release/tag on pinned main, conditional on permitted publication interface, no other effects; GRANTED / NOT EXECUTED as of preflight, environment blocker remains. C historical intent confirmed, existing bounded completed simulation and original evidence preserved, no replay. A integrated and closed unchanged. Authority-attribution clarification resolved; incident application finding and proposed targeted evaluation remain recorded; no new product work authorized. [Owner decision](decisions/PCM-003-AUTHREQ-008-CLAR-001_OWNER_DECISION_2026-12-18.md).


---

## AUTHREQ-008 B VERIFIED_COMPLETE / CLOSED — 2026-12-18

Bootstrap v2.0.0 stable release published and read back at https://github.com/KhaosMagnus/Project-Control/releases/tag/v2.0.0; release ID 488818244, tag direct commit 29fe93a8783dbf5b0539650fc3cf4fd3765f4320, tree 8d178111845c062db7fc80412e86c55145db7af0, title Project Control Bootstrap v2.0.0, draft=false, prerelease=false, assets=[] (native archives), GitHub immutable=false (no enforced release immutability claim; no settings changed). All protected/product refs unchanged. A integrated and C bounded simulation closed; B publication scope consumed. No actual adopter, no further release or product changes authorized. [Publication receipt](operations/PCM-REL-004_B_RELEASE_V2_0_0_PUBLICATION_RECEIPT_2026-12-18.md). Proposed next single real adopter pilot subject to separate scoped authority; incident regression remains proposed only.
