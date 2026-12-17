<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
    <img alt="Evan Skills — Plan with rigor. Build with proof." src="assets/hero-light.svg" width="100%">
  </picture>

  <p>
    <a href="https://github.com/awlu9547/evan-skills/actions/workflows/validate.yml"><img alt="Checks" src="https://img.shields.io/github/actions/workflow/status/awlu9547/evan-skills/validate.yml?style=flat-square&label=checks&labelColor=111827&color=0d9488"></a>
    <a href="https://github.com/awlu9547/evan-skills/releases"><img alt="Release" src="https://img.shields.io/github/v/release/awlu9547/evan-skills?style=flat-square&label=release&labelColor=111827&color=2563eb"></a>
    <a href="https://agentskills.io"><img alt="Agent Skills Standard" src="https://img.shields.io/badge/spec-Agent%20Skills-334155?style=flat-square&labelColor=111827"></a>
    <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-334155?style=flat-square&labelColor=111827"></a>
    <a href="README_ZH.md"><img alt="中文文档" src="https://img.shields.io/badge/docs-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-0f172a?style=flat-square&labelColor=111827"></a>
  </p>

  <p>
    <a href="#why-evan-skills">Why Evan Skills</a>
    &nbsp;·&nbsp;
    <a href="#how-it-works">How It Works</a>
    &nbsp;·&nbsp;
    <a href="#installation">Installation</a>
    &nbsp;·&nbsp;
    <a href="#quick-start">Quick Start</a>
    &nbsp;·&nbsp;
    <a href="#skills-architecture">Architecture</a>
    &nbsp;·&nbsp;
    <a href="README_ZH.md">中文说明</a>
  </p>
</div>

**Stop vibe-coding blind diffs.** `evan-skills` equips AI coding agents with a two-phase, stage-gated engineering methodology: **`evan-plan`** investigates your codebase read-only and freezes an out-of-repo `PLAN.md` contract; **`evan-build`** executes only the stages you authorize, filters automated review noise before fixing, and delivers verified local commits.

```bash
npx skills add awlu9547/evan-skills --global --skill '*' --yes
```

---

## Why Evan Skills

Most coding agents fail on non-trivial tasks for predictable reasons: they edit files before tracing callers, treat plan approval as carte blanche to rewrite twenty files, lose decisions across context compaction, or reflexively "fix" false-positive review comments and break working paths.

| Failure Mode in Default Agents | How `evan-plan` + `evan-build` Solves It |
| :--- | :--- |
| **Premature edits on guessed assumptions** | **`evan-plan` is strictly read-only.** Traces Git baseline, call graphs, and test gaps first; asks **one** unresolved question at a time with a recommended option. |
| **Plan clutter inside Git or state lost on compaction** | **`PLAN.md` lives outside the repository**, linked from the active worktree via `.git/evan-plan-ref` and updated with a 5-line handoff snapshot after every stage commit. |
| **"Looks good" triggers an uncontrolled rewrite** | **Freezing a plan (`FROZEN`) does not authorize code changes.** Execution scope, subagent relay, branch sync, and PR publication are separate explicit gates. |
| **Blindly "fixing" every noisy automated review comment** | **5-dimension review triage.** Every OCR or PR bot comment is filtered by *real existence, real user impact, risk magnitude, fix footprint, and regression risk* before touching code. |
| **Mid-flight requirement changes rewrite history** | **Controlled `REVISING` protocol.** Completed stage commits stay immutable; adjustments append an explicit compensation stage instead of silent `reset` / `amend`. |

---

## How It Works

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/workflow-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/workflow-light.svg">
    <img alt="Evan Skills 4-Stage Engineering Lifecycle" src="assets/workflow-light.svg" width="100%">
  </picture>
</div>

1. **Investigate before asking (`evan-plan`).** Audit `HEAD`, `merge-base`, branch protection, call chains, and existing test coverage—parallelizing read-only exploration when helpful. Ask one high-impact question at a time. When an architectural fork warrants an independent check, run an isolated [Plan B second opinion](skills/evan-plan/references/second-opinion.md) only with explicit consent.
2. **Freeze an adaptive contract (`DRAFT → FROZEN`).** Plans follow an [adaptive template](skills/evan-plan/references/plan-template.md) sized to the real risk of the change rather than arbitrary file-count tiers. Every stage defines concrete, observable acceptance examples (e.g., `value = 0 → render "0"; missing → render "—"`).
3. **Execute with a single writer per stage (`evan-build`).** Run stage-by-stage with human checkpoints or continuously across authorized stages, either single-threaded or via [subagent stage handoffs](skills/evan-build/references/handoff-protocol.md) in an isolated Git worktree. When a session grows heavy or compacts between stages, `evan-build` prompts a clean-session relay with full baseline context.
4. **Verify by risk and triage reviews calmly.** Every stage runs required checks and targeted self-review; high-risk stages touching contracts, permissions, concurrency, or persistence add Open Code Review (OCR). Review findings are triaged across five practical dimensions rather than fixed on autopilot.
5. **Revise and ship safely.** If contracts or scope shift mid-implementation, enter [`REVISING`](skills/evan-plan/references/revision-protocol.md) without erasing completed commits. Final branch conflict preflight (`git merge-tree`) and [PR feedback workflows](skills/evan-build/references/pr-workflow.md) distinguish local completion from remote publication.

---

## Installation

`evan-skills` ships both the standard `skills/<name>/SKILL.md` directory layout and native plugin manifests for Claude Code, Antigravity, Codex, Cursor, and Gemini CLI.

### `npx skills` CLI (Recommended)

Works across Agent Skills-compatible clients (requires [Node.js 18+](https://nodejs.org/)):

```bash
# Install both evan-plan and evan-build globally
npx skills add awlu9547/evan-skills --global --skill '*' --yes

# Or inspect / install individual skills
npx skills add awlu9547/evan-skills --list
npx skills add awlu9547/evan-skills --skill evan-plan --yes
npx skills add awlu9547/evan-skills --skill evan-build --yes
```

### Claude Code

Install directly via Claude Code's native plugin marketplace:

```text
/plugin marketplace add awlu9547/evan-skills
/plugin install evan-skills@evan-skills
```

Or symlink from a local clone for instant `git pull` updates:

```bash
git clone https://github.com/awlu9547/evan-skills.git ~/ai-skills/evan-skills
mkdir -p ~/.claude/skills
ln -s ~/ai-skills/evan-skills/skills/evan-plan ~/.claude/skills/evan-plan
ln -s ~/ai-skills/evan-skills/skills/evan-build ~/.claude/skills/evan-build
```

### Antigravity & Gemini CLI

Clone directly as an Antigravity plugin bundle (or symlink into `~/.agents/skills/`):

```bash
git clone https://github.com/awlu9547/evan-skills.git ~/.gemini/config/plugins/evan-skills
```

### Codex

Install via `npx skills` above, or symlink into `~/.codex/skills/` and invoke with `$evan-plan` or `$evan-build`:

```bash
git clone https://github.com/awlu9547/evan-skills.git ~/ai-skills/evan-skills
mkdir -p ~/.codex/skills
ln -s ~/ai-skills/evan-skills/skills/evan-plan ~/.codex/skills/evan-plan
ln -s ~/ai-skills/evan-skills/skills/evan-build ~/.codex/skills/evan-build
```

### Cursor, OpenCode, Pi & Other Agents

Copy or symlink `skills/evan-plan` and `skills/evan-build` into `~/.agents/skills/` (or `~/.pi/agent/skills/`):

```bash
mkdir -p ~/.agents/skills
ln -s ~/ai-skills/evan-skills/skills/evan-plan ~/.agents/skills/evan-plan
ln -s ~/ai-skills/evan-skills/skills/evan-build ~/.agents/skills/evan-build
```

---

## Quick Start

Invoke the skills by name or describe the workflow naturally:

| Goal | Copy-Ready Prompt |
| :--- | :--- |
| **Read-only root-cause audit** | `Use evan-plan to find out why zero values render blank. Report in chat only; write no files.` |
| **Draft & freeze a staged plan** | `Use evan-plan to plan a backward-compatible fix. Ask me one unresolved question at a time.` |
| **Independent Plan B comparison** | `Use evan-plan to list available models for an independent Plan B. Wait for my choice before dispatching.` |
| **Execute a single authorized stage** | `Use evan-build to execute stage 1 of the frozen plan. Commit locally and stop for review.` |
| **Continuous multi-stage build** | `Use evan-build to complete all stages of the frozen plan in one thread and run final checks. Do not push.` |
| **Revise a frozen plan mid-flight** | `Use evan-plan to add offline fallback criteria. Preserve completed stages and their commit history.` |
| **Resume across sessions** | `Use evan-build to verify the worktree, HEAD, and 5-line snapshot, then continue the next authorized stage.` |
| **Calm 5-dim PR feedback triage** | `Use evan-build to evaluate these PR review comments across 5 dimensions first. Do not edit, reply, or push yet.` |

---

## Skills Architecture

| Skill | Role | Core References |
| :--- | :--- | :--- |
| **[`evan-plan`](skills/evan-plan/README.md)** | Read-only codebase investigation, 1-by-1 decision grilling, adaptive `PLAN.md` drafting, `FROZEN` sign-off, and mid-flight revisions | [Adaptive Plan Template](skills/evan-plan/references/plan-template.md) · [Revision Protocol](skills/evan-plan/references/revision-protocol.md) · [Second Opinion (Plan B)](skills/evan-plan/references/second-opinion.md) |
| **[`evan-build`](skills/evan-build/README.md)** | Stage-authorized implementation, isolated worktree ownership, risk-graded verification & OCR, 5-line handoffs, and PR triage | [Validation & OCR Checklists](skills/evan-build/references/build-checklists.md) · [Stage Handoff Protocol](skills/evan-build/references/handoff-protocol.md) · [Final Checks & PR Workflow](skills/evan-build/references/pr-workflow.md) |

### Layered Configuration & Environment Adaptation

Both skills run **100% standalone out of the box** with safe defaults (storing `PLAN.md` outside the repository, protecting default/release branches, and requiring explicit confirmation for destructive or remote Git actions). They layer cleanly over your environment:

1. **User's live prompt** (highest precedence within host safety boundaries)
2. **Project conventions** (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, CI workflows)
3. **Optional machine-wide policy** (`~/.agents/instructions/CORE.md`, if you maintain a personal cross-agent rulebook for custom worktree naming or host plan directories)
4. **Skill defaults & graceful degradation** (e.g., falling back from `open-code-review` to `open-code-review-delegate` when no separate OCR API key is configured, or generating a `HANDOFF_SECOND_OPINION.md` packet when the host cannot dispatch a second model directly)

---

## License

Released under the [MIT License](LICENSE).
