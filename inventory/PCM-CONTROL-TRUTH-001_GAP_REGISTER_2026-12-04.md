# PCM-CONTROL-TRUTH-001 — Evidence/authority/identity gap register

**Cut:** 2026-12-04, before corrective commit. **Classification:** `MISSING_ROOT` (known in Git but missing canonical projection); `EVIDENCE_LIMITED` (partial/nonpublic evidence); `EXPECTED_PENDING` (correctly gated work not completed); `HISTORICAL_OPEN` (older documented dependency). Closure states refer to the **planned corrective snapshot** and require readback of the actual containing commit.

| ID | Severity | Domain / missing or unresolved fact | Evidence / impact | Disposition / next owner |
|---|---|---|---|---|
| CT-01 | CRITICAL | PCM-002 not in canonical instance registry | `INSTANCE_REGISTRY` last only PCM-001; 2026-11-22 takeover audit local, SHA `c5d053f3...` | REGISTER PCM-002 with qualified authority, predecessor and provenance; Control |
| CT-02 | CRITICAL | IQA-008 handoff had no `TARGET_INSTANCE_ID` | Handoff blob `c7057bf05fe95d1bb4526e93d9df420aa6f6c9f4`; assignment is not instance | Assign unique logical reviewer seat, corrected handoff, no retroactive dispatch; Control/Owner |
| CT-03 | HIGH | Current PROJECT_STATE stale since 22-Nov | Root blob `edd9b476ac4f55866b645ce976f17f8c71db3f60` | Update current projection; do not erase history |
| CT-04 | HIGH | REQUEST_LEDGER lacks recent grants/QA | Root blob `aea59a8d203107d107a83a0d4b45691f94dcd086` | Append G-C, G-PUB-A/B/C, IQA-008 hold and scope |
| CT-05 | HIGH | DECISION_REGISTER lacks current Owner decisions | Root blob `6de25ee4f502c5343dea372402fc2549cbc5df11` | Append decisions with authority provenance grade |
| CT-06 | HIGH | ARTIFACT_INDEX lacks R1-R8 and QA statuses | Root blob `1d595b380ffd8459ec374d9d1b063f5af509b8b9` | Index exact branch/file and reporting status |
| CT-07 | HIGH | ROLE_REGISTRY still centers on PCM-001 | Root blob `624e1efa155e9e731fd1dbf2f064a0b5055c5aae` | Append PCM-002 and new QA logical role, no new grants |
| CT-08 | HIGH | README / recovery navigation lacks current governance | Root README and R2 route before IQA-008 hold | Point readers to current control projection |
| CT-09 | HIGH | IQA-008 has no independent readback or verdict | R8 blob `0370926e...`; new seat not bound to chat | `AUTHORIZED / NOT DISPATCHED`; Owner routes and reviewer ACK, then QA |
| CT-10 | MEDIUM | Historical reviewer instances for IQA-001..007 not registered | Reports identify assignment/reviewer, but cannot prove `instance_id` | `HISTORICAL_INSTANCE_ID_UNVERIFIED`; future registrations only; Control |
| CT-11 | MEDIUM | Historical PCM-001→002 Owner act not externally primary | Local takeover audit and conversation context, no authenticated portable Owner turn | SECONDARY attribution until original/Owner attestation; Owner |
| CT-12 | MEDIUM | G-C and G-PUB grants rest on transcriptions | G-C filename and G-PUB-A receipt show claims but not original chat message | Maintain secondary grade; owner attestation if needed |
| CT-13 | MEDIUM | No root record of independent recovery comparison | Both reports in `reviews/centralization`; both A PASS / B REVISE | Link to originals and R2 successor; Control |
| CT-14 | MEDIUM | GOV-AUTHREQ R2 focused dual QA absent in current root | Two historical reports stored outside central public repo, local improvement audit notes DESIGN PASS (CONDITIONAL) | Refer to exact originals, verify custody before publication; Control/QA |
| CT-15 | MEDIUM | Local-only original work omitted from GitHub | takeover audit, builder draft, improvement audit, two Grok QA and annex; some private work | Hash-reference by evidence class, classify before publication; Control/Owner |
| CT-16 | MEDIUM | P0 restricted exact-byte custody still unresolved | P0 catalog and retention assessment, four frozen ZIPs and ancillary evidence | Audit physical retention/access; no public dump; Owner |
| CT-17 | MEDIUM | SUPPLEMENTARY early QA chat/actor bindings unknown | Original QA texts cannot identify each independent active chat/account | No fabricated identifiers, gather intake provenance prospectively |
| CT-18 | MEDIUM | V1.0 and R5→R8 compatibility/release gates | `main` README-only; R5 design-only; R8 pending QA | Implementation / technical QA / compatibility / Owner decision; product |
| CT-19 | MEDIUM | IMP-07 inclusion decision | Proposed only; R8 candidate is not adoption | Owner scope GRANTED/REVISE/DEFERRED separate from QA |
| CT-20 | MEDIUM | R5 implementation plan is not a granted execution | R5 accepted design only, builder successor not implemented | prepare gated plan, no product write without grant |
| CT-21 | LOW | G2-B/P8 and unipersonal amendment remain historical open | archived INCONCLUSIVE, NOT ACCEPTED; not a newly invented problem | Preserve STOP and decide future disposition, Owner |
| CT-22 | LOW | G3/G4/G5 historical deferred | project checkpoint, not current implicit task | Owner controls reactivation |
| CT-23 | LOW | SemVer proposal not adopted | `PCM-VERSIONING-001`; v1.0 frozen | do not label successor version without accepted policy |
| CT-24 | MEDIUM | Cross-chat/global completeness cannot be independently certified | Project chat exports, private Libraries and external provider stores not exhaustively enumerable from GitHub | Declare `UNVERIFIED_OUTSIDE_OBSERVED_SOURCES`; don't claim zero omissions |

## Local-only evidence snapshot (not automatically public or approved)
- `PCM-002_TAKEOVER_READ_ONLY_AUDIT_2026-11-22.md`: 11,119 bytes; SHA-256 `c5d053f37c4ddb5f675c1686cf7a486c1a547f6c670b9fa41ffe85ed8c971ae5` — historic successor analysis.
- `PCM-P1-DES-001_PORTABLE_SUCCESSOR_BUILDER_DESIGN_DRAFT_2026-11-22.md`: 7,271 bytes; SHA-256 `a37c3d6f6b62f00c21f725c6c3e59c86d164a02930cc1454809d75b9353ca11f` — unaccepted builder design.
- `PCM-IMPROVEMENT-AUDIT-001_READ_ONLY_2026-11-30.md`: 16,067 bytes; SHA-256 `8203b83354dbf7ab7b0f1f0de64e09a575879ef82d1a56bb55f52e329310fa7b` — previous improvement audit, not original Owner decision.
- `PCM-GOV-AUTHREQ-DES-001_IQA-001_GROK_REPORT.md`: 6,459 bytes; SHA-256 `fbdc203ba5bd8ba8a37653fbab009d9bd6b63b2add2c8b05dd6eeeb45e0f8dbe`.
- `PCM-GOV-AUTHREQ-DES-002_IQA-002_GROK_REPORT.md`: 7,071 bytes; SHA-256 `22689b8d11b59777bb4802351d907512bafbfb745302e25f51d82feffebeb668`.
- `PCM-GOV-AUTHREQ-DES-002_IQA-002_GROK_SUPPLEMENTARY_ANNEX.md`: 5,599 bytes; SHA-256 `10a03523558ea5fe26879b92b44c6d1ec0759dd197b5dcd45048d67bf7c1dc28`.
- `PCM-P1-VNEXT-DES-008_R8_VS_R7.patch`: 33,969 bytes; SHA-256 `696f329beee2c990a5caf9df90db29a5d27a2ae1ac3a8bee9a486f6e53e698c2` — local delta evidence; R8 original is already GitHub-published.

**Do not assume these local files persist for another chat.** Their hashes document what was accessible in this audit; verified GitHub ingestion or an explicitly authorized controlled custody source is needed for durable retrieval. No confidential/original private bytes are silently published here.

## Closure rules
- CT-01..08 may be marked `CORRECTED_AT_COMMIT` only after the conditional meta-commit and readback of its exact files.
- CT-09 remains `PREPARED_NOT_DISPATCHED` until observed Owner delivery and recipient ACK; reviewer independence is assessed then, not granted by an ID.
- CT-10..24 remain pending or qualified unless evidence and competent disposition exists. No automatic acceptance/release/adoption.
