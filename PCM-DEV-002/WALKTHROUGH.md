# PCM-DEV-002 · Fresh bootstrap walkthrough

Author-side local fixture `ORION-FIXTURE`, Linux with Git 2.56.1 and Python 3.12.16. The fixture began with an empty Git repository and no product refs, existing governance, candidate, run history or external service. Fixture identities and a fixture-only Owner decision were used. No external adoption or runtime interaction was tested.

| Step | Executed action and observation |
|---|---|
| Distribution | Compared outer SHA-256, membership, regular modes and CRCs. Checked all 15 payload SHA-256 values and extracted to a new directory. |
| Initial governance | Inspected the empty Git state. Prepared an explicit fixture grant, one pinned protocol and records for state, roles, instance and requests using the packaged guide and templates. Established separate governance and later artifact refs. |
| Conditional publication | Created a local root commit from exactly six governance paths, then created `refs/heads/governance` with `git update-ref` and an all-zero expected old value. A repeat with the now staled expected absence failed. Verified reachable paths and protocol bytes at the resulting checkpoint. |
| Classified exchange | Created a separate `refs/heads/fixture-exchange` snapshot by an absence-guarded local write. Deposited the synthetic bootstrap return with its SHA-256 manifest and compared exact bytes on readback. Checked the two expected refs and the preserved governance checkpoint. |
| Transfer | Ran the checker from the extracted package root. A synthetic correlated REPORT pointing to the exchange revision passed structurally. Removing the required correlation made the checker fail. |

Exact local fixture object IDs and output are in `WALKTHROUGH_RUN.txt`. The sample human decisions, scope and identity are synthetic. The walkthrough exercises local storage and structural routing. Authentication, permission enforcement, cross-instance receipt and recovery on a real adopter remain outside this evidence. QA has not independently reproduced the exercise.
