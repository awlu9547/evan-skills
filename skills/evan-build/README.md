# `evan-build` Skill

[中文说明](README_ZH.md)

`evan-build` executes `FROZEN` out-of-repo `PLAN.md` plans continuously across stages with a single writing agent—handling worktree creation, strict strong-relevance diff checks, end-of-batch verification, bounded Open Code Review, business-only commits that follow the project's convention, 5-line handoff snapshots back to `PLAN.md`, authorized per-stage sub-agent handoffs, PR-ready branch closure, and PR review-feedback fixes.

## What To Use It For

- Running all stages continuously by default with per-stage verification and commits (stopping per stage only when explicitly requested).
- Keeping the write boundary clear: only the main agent edits code, `PLAN.md`, and commits; sub-agents may be dispatched for read-only investigation (callers, legacy-data compatibility, missed cases) and return evidence with paths and symbols only.
- Verifying per batch of behavior changes: run acceptance and regression checks against the final content of a batch and reuse earlier results when nothing relevant changed; a bug fix must show the failure before and the pass after.
- Running tests and review on the same revision: pause after a batch finishes, point both verification and Open Code Review at that revision, then fix once—no reviewing stale code.
- Deciding on tests first: reuse existing cases that would catch the mistake, skip new tests for wording- or comment-only changes, and add the smallest regression only where key behavior or a reproduced bug lacks coverage.
- Auditing `git diff --stat` against `PLAN.md`'s strong-relevance file list and running bounded Open Code Review (1 pass by default, at most 1 high-risk follow-up).
- Committing only the code, tests, and supporting files needed for the stage, then writing real short SHAs, 5-state progress, and 5-line handoff snapshots to out-of-repo `PLAN.md`.
- Handing off across stages via sub-agents (`delegate_task` with `mode: "wait"` and `isolation: "shared"` in the same thread) when the plan records `接力授权: 已确认` (otherwise pausing to report), and at final wrap-up running `git fetch`, a `git merge-tree` precheck, a whole-branch review, offering `ci-test`, and generating a PR-ready delivery summary.
- Writing commit messages per the project's convention (the plan's `提交规范` and `关联工单`; Simplified Chinese only when no convention exists).
- Handling PR review comments or CI failures after the PR is open as an appended review-fix stage; commits stay local and pushing is your decision.

## Workflow

1. **Locate Plan, Create Worktree & Dual-Check**: Find `PLAN.md` via your path, then the pointer file inside the worktree, then the default path, and confirm it is `FROZEN`; create the sibling worktree `../<repo-dir>-<slug>` (or `~/.t3/worktrees/<owner__repo>/<slug>` fallback if specified/unwritable, and write the pointer file) in Stage 1 when planned; on later stages run `git fetch` and verify the 5-line handoff snapshot against real Git `HEAD`, switching to `REVISING` if new reference-branch commits affect the plan.
2. **Single-Writer Implementation, Diff Check & Batch Verification**: Implement minimal changes only in the plan's designated branch and worktree; the main agent alone edits code, `PLAN.md`, and commits, while sub-agents stay read-only. Check `git diff --stat` for strict relevance, then run acceptance and cross-module regression against the final content and walk through the plan's acceptance examples one by one.
3. **Review, Commit & Relay**: Start one Open Code Review together with verification, commit pure business changes following the project's convention, write the real short SHA and 5-line handoff snapshot to out-of-repo `PLAN.md`, and keep moving into the next stage without waiting for approval. Once authorized, dispatch a sub-agent per stage (`delegate_task`, `mode: "wait"`, `isolation: "shared"`, titled `阶段<N>：<阶段名>`) to keep progressing within the same thread, then present a PR-ready summary awaiting user confirmation before syncing and merging per the plan's sync and merge methods; pushing and PR creation remain the user's decision.

## Typical Requests

- "Execute `~/.t3/plans/<owner__repo>/<slug>/PLAN.md` continuously."
- "Run the plan and stop to report after each stage."
- "Check the handoff snapshot in `PLAN.md` and finish the remaining stages."

## What You Need To Provide

- Path to a `PLAN.md` marked `状态: FROZEN`.
- Optional instruction if you want to pause after each stage (continuous execution is the default).
- Confirmation before final local merge/temp-branch deletion, remote push, or PR creation.

## Outputs

- Business-only stage commits that follow the project's commit convention.
- Updated out-of-repo `PLAN.md` recording 5-state progress, real short SHAs, key decisions, and 5-line handoff snapshots.
- Per-stage sub-agent handoff progress within the same thread (or pause-and-report when unauthorized), plus a PR-ready summary at final closure.

## Boundaries

- Will not start implementation unless `PLAN.md` is `FROZEN`; sets the plan to `REVISING` and routes back to `evan-plan` if scope, public contracts, or acceptance criteria must change.
- Never creates extra branches or worktrees for parallelism, and never lets a sub-agent edit code, edit the plan, or commit.
- Never performs `git push`, PR creation or update, PR merge, force-push, or deployment without your explicit per-action authorization; when the `git merge-tree` precheck finds conflicts it only reports them.
- Never auto-dispatches stage relay sub-agents without your recorded authorization.
- Stage review uses `open-code-review` (`ocr` CLI, automatically passing `PLAN.md` or stage context as background) or falls back to `open-code-review-delegate`; automated per-stage relay uses sub-agent dispatch (`delegate_task` with `mode: "wait"` and `isolation: "shared"`), and falls back to single-thread continuation or pausing to report when unavailable.

## Related Skills

- [`evan-plan`](../evan-plan/README.md): Produces and freezes the staged `PLAN.md` before building begins.
