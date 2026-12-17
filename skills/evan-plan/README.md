# evan-plan · From request to testable plan

[中文说明](README_ZH.md) · [Entry point](SKILL.md) · [Implementation](../evan-build/README.md)

Plan fixes, features and improvements in an existing Git project. Provide the goal, behavior to preserve and known constraints. Example: “Investigate the missing zero value and propose a plan. Read only.”

- Trace the implementation, impact and verification gaps. Parallelize fact finding only as useful within existing permissions.
- Ask one unresolved decision at a time and recommend an answer. Default to one proposal. Consider a [second opinion](references/second-opinion.md) on request or for material trade-offs; obtain approval before invoking another model.
- Use the [adaptive template](references/plan-template.md) for the baseline, scope, observable acceptance criteria, progress and permissions. Separate stage checkpoints from execution style. Record authorized handoffs, first-stage coverage and fallback policy. Stage count is not a hard threshold.
- Strictly read-only requests produce a conversational proposal only. When writing is authorized, keep PLAN.md outside the repo. Approval freezes it without authorizing implementation, draft removal or publishing. [Revisions](references/revision-protocol.md) preserve existing history without forced migration.

Works standalone out of the box with safe defaults, respects project rules (`AGENTS.md` / `CLAUDE.md` / `GEMINI.md`), and optionally inherits `~/.agents/instructions/CORE.md` if present.
