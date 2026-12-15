# evan-build · Deliver authorized stages

[中文说明](README_ZH.md) · [Entry point](SKILL.md) · [Planning](../evan-plan/README.md)

Example: “Run stage 2 of the frozen plan, verify, commit locally and stop.” Provide a path or identifiable task. Verify the branch, worktree, baseline and progress first. Preserve legacy plans without inferring permissions from size labels.

- Checkpoints control when to pause; handoff permissions determine who writes. Follow the [handoff protocol](references/handoff-protocol.md): one writer per stage, parent verifies the result. Automatic single-thread fallback requires a handoff known not to have started, explicit prior permission, a safe workspace and an authorized parent.
- [Stage checks](references/build-checklists.md): run required validation and focused self-review every stage. Add OCR for high risk. Record the actual commit, four-column progress and five-line snapshot. Return scope or contract changes to planning; a tooling outage alone does not unfreeze the plan.
- [Final acceptance and PR feedback](references/pr-workflow.md): reuse only a complete, unblocked OCR review of the same base, entire diff and acceptance scope, with evidence. Partial reviews cannot be combined to meet this requirement.
- Stage approval does not authorize synchronization, pushing, PR operations, deletion or history rewrites. Distinguish local completion from publication.
