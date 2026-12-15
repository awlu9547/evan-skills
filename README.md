<div align="center">
  <p>
    <img src="assets/readme-banner-en.jpg" alt="Evan Skills: Engineering-Grade AI Agent Workflow" width="100%">
  </p>
  <p>
    <a href="LICENSE"><img alt="License" src="https://img.shields.io/badge/license-MIT-2ea44f"></a>
    <a href="#3-installation"><img alt="Install" src="https://img.shields.io/badge/install-Claude%20Code%20%7C%20Codex%20%7C%20Pi-111827"></a>
    <a href="#4-skills-index"><img alt="Skills" src="https://img.shields.io/badge/skills-2-0ea5e9"></a>
    <a href="README_ZH.md"><img alt="Language" src="https://img.shields.io/badge/language-%E4%B8%AD%E6%96%87%20%7C%20English-1f6feb"></a>
  </p>
  <p>
    <a href="#2-quick-start">Quick Start</a>
    · <a href="#3-installation">Install</a>
    · <a href="#4-skills-index">Skills Index</a>
    · <a href="#5-runtime-dependencies-and-environment-adaptation">Environment</a>
    · <a href="#6-license">MIT License</a>
    · <a href="README_ZH.md">中文说明</a>
  </p>
</div>

---

Turn a request into verified local commits with two skills. **`evan-plan` investigates and drafts a plan. `evan-build` implements only the stages you authorize.** They share a `PLAN.md` outside the repository. Approving the plan does not start implementation.

## Contents

- [1. Workflow Philosophy](#1-workflow-philosophy)
- [2. Quick Start](#2-quick-start)
- [3. Installation](#3-installation)
  - [3.1 `npx skills`](#31-npx-skills)
  - [3.2 Claude Code](#32-claude-code)
  - [3.3 Codex](#33-codex)
  - [3.4 Pi and Other Agents](#34-pi-and-other-agents)
- [4. Skills Index](#4-skills-index)
- [5. Runtime Dependencies and Environment Adaptation](#5-runtime-dependencies-and-environment-adaptation)
- [6. License](#6-license)

## 1. Workflow Philosophy

1. **Investigate before asking.** Check the Git baseline, trace callers and identify gaps in existing tests. Parallelize read-only investigation when useful and permitted. Ask one unresolved question at a time and recommend an answer. Start with one proposal. Consider an [independent second opinion](skills/evan-plan/references/second-opinion.md) on request or for significant trade-offs, and get approval before invoking another model.
2. **Fit the plan to the task.** The [adaptive template](skills/evan-plan/references/plan-template.md) has no file-count tiers. Define scope, risks and observable acceptance examples for each stage: “Zero → show 0; missing data → show —.” Approval moves the plan from `DRAFT` to `FROZEN`. Starting work requires separate authorization.
3. **Decide when to pause and who writes.** Choose stage checkpoints or continuous execution independently of single-thread execution or authorized handoffs. Each stage has one writer who verifies, reviews, commits locally and records the commit and handoff snapshot. The parent agent verifies each handoff.
4. **Review by risk.** Every stage gets required validation and focused self-review. High-risk stages also get Open Code Review (OCR). Review the full branch before delivery. Reuse a complete, documented OCR review only if the baseline, entire diff and acceptance scope match and no blockers remain. Separate stage reviews cannot substitute for an integration review.
5. **Preserve history and authorize publication separately.** If scope, contracts or acceptance criteria change, enter [`REVISING`](skills/evan-plan/references/revision-protocol.md). Revise only affected work and confirm before freezing again. Added stages need new authorization. Confirm synchronization, pushes, PR actions and cleanup separately.

## 2. Quick Start

Once installed, mention the skill explicitly or describe your task naturally. Copy-ready prompts:

| What You Want | Prompt Example |
|---|---|
| Investigate without writing | `Use evan-plan to find out why zero values appear blank. Report in chat only; write no files.` |
| Draft a plan | `Use evan-plan to plan a fix that preserves the existing API. Ask me one question at a time.` |
| Compare two proposals | `Use evan-plan to list available models for Plan B. Wait for my choice before drafting independently and comparing evidence.` |
| Run one stage | `Use evan-build to execute stage 2 of the frozen plan. Stop and report after committing locally.` |
| Run continuously | `Use evan-build to complete all stages of the frozen plan and final checks in one thread. Do not push.` |
| Revise the plan | `Use evan-plan to add offline acceptance criteria. Preserve completed stages and their commit history.` |
| Resume work | `Use evan-build to check the worktree, HEAD and handoff snapshot, then resume the next authorized stage.` |
| Assess PR feedback | `Use evan-build to verify these review comments and propose fixes first. Do not reply or push.` |

## 3. Installation

`evan-skills` follows the standard `skills/<skill-name>/SKILL.md` layout, making each subdirectory an independently installable skill unit.

### 3.1 `npx skills`

Requires [Node.js 18 or newer](https://nodejs.org/). List available skills in this repository first:

```bash
npx skills add awlu9547/evan-skills --list
```

Install all skills globally (recommended):

```bash
npx skills add awlu9547/evan-skills --global --skill '*' --yes
```

Or install only a specific skill for your current project or globally:

```bash
npx skills add awlu9547/evan-skills --skill evan-plan --yes
npx skills add awlu9547/evan-skills --skill evan-build --yes
```

### 3.2 Claude Code

You can install via `npx skills` above, or keep a local clone and symlink into `~/.claude/skills/`:

```bash
git clone https://github.com/awlu9547/evan-skills.git ~/ai-skills/evan-skills
mkdir -p ~/.claude/skills
ln -s ~/ai-skills/evan-skills/skills/evan-plan ~/.claude/skills/evan-plan
ln -s ~/ai-skills/evan-skills/skills/evan-build ~/.claude/skills/evan-build
```

Run `git pull` inside `~/ai-skills/evan-skills` whenever you want to update.

### 3.3 Codex

Install via `npx skills`, or clone and symlink into `~/.codex/skills/`:

```bash
git clone https://github.com/awlu9547/evan-skills.git ~/ai-skills/evan-skills
mkdir -p ~/.codex/skills
ln -s ~/ai-skills/evan-skills/skills/evan-plan ~/.codex/skills/evan-plan
ln -s ~/ai-skills/evan-skills/skills/evan-build ~/.codex/skills/evan-build
```

Start a new session and invoke with `$evan-plan` or `$evan-build`.

### 3.4 Pi and Other Agents

For Pi, OpenCode, or other Agent Skills-compatible tools, copy or symlink the full skill directories into your agent's skills folder (e.g., `~/.agents/skills/` or `~/.pi/agent/skills/`):

```bash
mkdir -p ~/.agents/skills
cp -R ~/ai-skills/evan-skills/skills/evan-plan ~/.agents/skills/
cp -R ~/ai-skills/evan-skills/skills/evan-build ~/.agents/skills/
```

## 4. Skills Index

| Skill | Status | Purpose | Typical Triggers | Details |
|---|---|---|---|---|
| [`evan-plan`](skills/evan-plan/README.md) | `Stable` | Investigate, draft, freeze or revise a plan | Plan a fix, revise a plan | [Plan template](skills/evan-plan/references/plan-template.md) |
| [`evan-build`](skills/evan-build/README.md) | `Stable` | Implement authorized stages, verify, review and commit locally | Run stage N, resume work | [Validation and review](skills/evan-build/references/build-checklists.md) |

## 5. Runtime Dependencies and Environment Adaptation

You need Git, an agent that can load skill directories and the project's validation tools. The local policy file referenced by the skills, `~/.agents/instructions/CORE.md`, is not bundled. If it is absent, specify a plan path outside the repository and clarify branch, worktree and approval rules. Strictly read-only requests never fetch or write plans or pointers.

| Scenario | Requirements | If unavailable |
|---|---|---|
| Find an existing plan | Supply an absolute path or use the worktree's `evan-plan-ref` pointer | Check the current host's location and ask if ambiguous. Legacy plans need no migration. Missing permissions never imply consent. |
| Independent Plan B | User approval and a host that can dispatch another model | Choose one proposal or prepare a handoff. Nothing is sent externally by default. |
| [Stage handoff](skills/evan-build/references/handoff-protocol.md) | Authorization for this stage, exclusive writing in the designated worktree and a way to return results | Automatic single-thread fallback requires an authorized handoff known not to have started, prior permission in the plan, a safe worktree and an authorized parent. Pause if the handoff status is unknown. |
| [Required OCR](skills/evan-build/references/build-checklists.md) | `open-code-review` with the local `ocr` CLI and a configured model | Try `open-code-review-delegate` if native review is unavailable. It still needs the CLI. Incomplete required coverage blocks completion. |
| [Final checks and PR feedback](skills/evan-build/references/pr-workflow.md) | Check the target branch, conflicts and required checks. Distinguish local completion from publication. | Report anything unverified. Local CI cannot replace required remote checks. |

## 6. License

Released under the [MIT License](LICENSE).
