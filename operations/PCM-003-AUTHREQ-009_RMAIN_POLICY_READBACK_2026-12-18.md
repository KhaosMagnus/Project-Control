# PCM-003-AUTHREQ-009 — R-MAIN policy applied / exact readback
2026-12-18 Mexico City. Granted @ aacdb8a2b28100bf3532272cc3480bdf82a8f8a9, blob 05a88081742327ba6153c7e29ae46aa1e7af4e54. Owner approved permanent single-Owner model; no transient bypass. Browser identity observed KhaosMagnus, authenticated admin settings, Collaborators page stated 0 direct collaborators, only Owner can contribute; observation limited to direct collaborators, not comprehensive installed integration/credential audit. No access change. UI [R-MAIN settings](https://github.com/KhaosMagnus/Project-Control/settings/rules/27709862): change Required approvals 1→0; PR remains checked, no bypass, target main, deletion/force-push/linear protections enabled, squash/rebase intact, unattributed Copilot extra review remains checked. Saved; connector independently read live REST rulesets. API rule before/after comparison exact except authorized count and updated_at. R-META 27717600 and PCM-GENESIS-SAFETY 27708103 exact unchanged.

Before/after R-MAIN pull_request parameters (actual JSON):
```json
{
  "before": {
    "required_approving_review_count": 1,
    "dismiss_stale_reviews_on_push": false,
    "required_reviewers": [],
    "require_code_owner_review": false,
    "require_last_push_approval": false,
    "required_review_thread_resolution": false,
    "require_extra_approval_for_unattributed_changes": true,
    "allowed_merge_methods": [
      "squash",
      "rebase"
    ]
  },
  "after": {
    "required_approving_review_count": 0,
    "dismiss_stale_reviews_on_push": false,
    "required_reviewers": [],
    "require_code_owner_review": false,
    "require_last_push_approval": false,
    "required_review_thread_resolution": false,
    "require_extra_approval_for_unattributed_changes": true,
    "allowed_merge_methods": [
      "squash",
      "rebase"
    ]
  }
}
```
R-MAIN still active, no bypass, conditions include only refs/heads/main, rules deletion, non_fast_forward, pull_request, required_linear_history. Actual updated_at 2026-12-18T02:09:07.733-06:00. See [effective rule](https://github.com/KhaosMagnus/Project-Control/rules/27709862). Other ruleset metadata unchanged. No additional branch or access changes. Remaining control risk: a permitted actor may merge a PR without recorded acceptance if it disregards governance; no automated enforcement of the recorded QA/Owner acceptance gate is claimed. Current grant is not a release/pilot grant.

PR #1 readback OPEN, author KhaosMagnus, mergeable=true, mergeable_state=clean, no merge yet; exact base 6d6f3639bc0cb84bc76845ad66f859e3fa1117bb and head 7d7365d93a396aa2cd10b5941da4149d8a3f6de5. Live main/dev/release unchanged, control aacdb8a2b28100bf3532272cc3480bdf82a8f8a9. Resume exact prior integration under AUTHREQ-008 A, not a new QA. [Continuation](../handoffs/PCM-REL-004-INT-002_PCM-INT-001_PR1_RESUME_2026-12-18.md).
