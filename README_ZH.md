<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-zh-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-zh-light.svg">
    <img alt="Evan Skills — 严谨规划，实证交付。" src="assets/hero-zh-light.svg" width="100%">
  </picture>

  <p>
    <a href="https://github.com/awlu9547/evan-skills/actions/workflows/validate.yml"><img alt="Checks" src="https://img.shields.io/github/actions/workflow/status/awlu9547/evan-skills/validate.yml?style=flat-square&label=checks&labelColor=111827&color=0d9488"></a>
    <a href="https://github.com/awlu9547/evan-skills/releases"><img alt="Release" src="https://img.shields.io/github/v/release/awlu9547/evan-skills?style=flat-square&label=release&labelColor=111827&color=2563eb"></a>
    <a href="https://agentskills.io"><img alt="Agent Skills Standard" src="https://img.shields.io/badge/spec-Agent%20Skills-334155?style=flat-square&labelColor=111827"></a>
    <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-334155?style=flat-square&labelColor=111827"></a>
    <a href="README.md"><img alt="English Docs" src="https://img.shields.io/badge/docs-English-0f172a?style=flat-square&labelColor=111827"></a>
  </p>

  <p>
    <a href="#为什么需要-evan-skills">为什么需要</a>
    &nbsp;·&nbsp;
    <a href="#工作流机制">工作流机制</a>
    &nbsp;·&nbsp;
    <a href="#安装方式">安装方式</a>
    &nbsp;·&nbsp;
    <a href="#快速开始">快速开始</a>
    &nbsp;·&nbsp;
    <a href="#技能架构与参考协议">架构索引</a>
    &nbsp;·&nbsp;
    <a href="README.md">English</a>
  </p>
</div>

**告别无脑盲改代码。** `evan-skills` 为 AI 编程 Agent 提供一套分阶段、重证据的工程化研发闭环：**`evan-plan`** 先做严格只读源码查证并在仓库外冻结 `PLAN.md` 契约；**`evan-build`** 严格按你授权的阶段实施、用五维标尺筛除无意义的审查噪音，并交付经验证的本地提交。

```bash
npx skills add awlu9547/evan-skills --global --skill '*' --yes
```

---

## 为什么需要 Evan Skills

在真实工程项目里，默认 Agent 往往倒在几个老毛病上：没摸清调用链就急着改代码、把“方案看着不错”当成“一口气改二十个文件”的授权、长会话压缩后失忆串台，或者看到自动化审查意见就下意识照单全收，结果把原本完好的主路径改坏。

| 默认编码 Agent 的常见翻车点 | `evan-plan` + `evan-build` 的工程化解法 |
| :--- | :--- |
| **没查清上下文就凭猜测下刀** | **`evan-plan` 全程只读查证**：先摸清 Git 基准、真实调用链与测试缺口；未决取舍**一次只问一题**并给出推荐项。 |
| **计划文件污染仓库，或长对话压缩后失忆** | **`PLAN.md` 统一保存在仓库外**，通过 `.git/evan-plan-ref` 指针关联工作区；每阶段提交后回写 5 行交接快照，跨会话无损接力。 |
| **定稿即失控暴走，越权顺手重构** | **定稿（`FROZEN`）不等于授权开工**：阶段实施、子 Agent 接力、分支同步、推送与 PR 操作均为独立显式授权门。 |
| **看到审查标签就盲目顺从修改，越修越乱** | **五维冷静分诊**：面对 OCR 或 PR 审查评论，先拉通真实链路按“真实存在、真实发生、风险大小、修复面、是否伤已有功能”过筛，拒绝过度防御。 |
| **中途改需求直接抹掉历史提交** | **`REVISING` 受控修订协议**：已完成阶段的提交与快照保持不可变，需要调整时追加显式“补偿阶段”，绝不静默 `reset` / `amend`。 |

---

## 工作流机制

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/workflow-zh-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/workflow-zh-light.svg">
    <img alt="Evan Skills 四步工程闭环" src="assets/workflow-zh-light.svg" width="100%">
  </picture>
</div>

1. **先查证，再提问（`evan-plan`）**：核对 `HEAD`、`merge-base`、受保护分支、调用方与测试覆盖缺口，在权限内按需并行只读调研。遇到重大技术路线分歧且经你同意时，才派发上下文严格隔离的[独立方案 B](skills/evan-plan/references/second-opinion.md) 做证据比对。
2. **自适应冻结契约（`DRAFT → FROZEN`）**：[自适应计划模板](skills/evan-plan/references/plan-template.md)不搞僵化的文件数分档，按任务实际复杂度裁剪章节，但强制每阶段写清**可观察的验收例子**（如 `数值为 0 → 显示 0；缺失 → 显示 —`）。
3. **单一写入负责人分阶段推进（`evan-build`）**：自由组合“逐阶段停下确认 / 连续执行”与“主线程执行 / [子 Agent 阶段接力](skills/evan-build/references/handoff-protocol.md)”。每阶段在约定工作区独占写入；当长会话发生过上下文压缩或变重时，在阶段收口处主动提醒切新会话干净接力。
4. **按风险分级验证 + 五维审查过筛**：每阶段完成必需门禁与针对性自查；触及对外契约、权限隐私、并发或数据一致性的高风险阶段加跑 Open Code Review（OCR），并用五维标尺筛掉脱离上下文的伪问题。
5. **受控修订与安全发布**：中途范围或契约变更走 [`REVISING` 修订协议](skills/evan-plan/references/revision-protocol.md)；最终收口通过 `git merge-tree` 无副作用预检冲突，按 [PR 工作流](skills/evan-build/references/pr-workflow.md)严格区分“本地验证完成”与“远端推送发布”。

---

## 安装方式

仓库同时遵循标准 `skills/<name>/SKILL.md` 规范，并内置了 Claude Code、Antigravity、Codex、Cursor 与 Gemini CLI 原生插件清单。

### `npx skills` 一键安装（推荐）

适用于所有兼容 Agent Skills 规范的客户端（需 [Node.js 18+](https://nodejs.org/)）：

```bash
# 全局安装全部技能（evan-plan + evan-build）
npx skills add awlu9547/evan-skills --global --skill '*' --yes

# 查看列表或按需安装单个技能
npx skills add awlu9547/evan-skills --list
npx skills add awlu9547/evan-skills --skill evan-plan --yes
npx skills add awlu9547/evan-skills --skill evan-build --yes
```

### Claude Code

支持通过 Claude Code 原生插件市场两行命令安装：

```text
/plugin marketplace add awlu9547/evan-skills
/plugin install evan-skills@evan-skills
```

也可本地克隆后软链到 `~/.claude/skills/`，后续 `git pull` 即可更新：

```bash
git clone https://github.com/awlu9547/evan-skills.git ~/ai-skills/evan-skills
mkdir -p ~/.claude/skills
ln -s ~/ai-skills/evan-skills/skills/evan-plan ~/.claude/skills/evan-plan
ln -s ~/ai-skills/evan-skills/skills/evan-build ~/.claude/skills/evan-build
```

### Antigravity 与 Gemini CLI

可直接克隆为 Antigravity 插件包（或软链至 `~/.agents/skills/`）：

```bash
git clone https://github.com/awlu9547/evan-skills.git ~/.gemini/config/plugins/evan-skills
```

### Codex

通过上方 `npx skills` 安装，或软链至 `~/.codex/skills/`，新开会话后用 `$evan-plan` / `$evan-build` 调用：

```bash
git clone https://github.com/awlu9547/evan-skills.git ~/ai-skills/evan-skills
mkdir -p ~/.codex/skills
ln -s ~/ai-skills/evan-skills/skills/evan-plan ~/.codex/skills/evan-plan
ln -s ~/ai-skills/evan-skills/skills/evan-build ~/.codex/skills/evan-build
```

### Cursor、OpenCode、Pi 及其他 Agent

将两个技能目录软链或复制到 `~/.agents/skills/`（或 `~/.pi/agent/skills/`）即可：

```bash
mkdir -p ~/.agents/skills
ln -s ~/ai-skills/evan-skills/skills/evan-plan ~/.agents/skills/evan-plan
ln -s ~/ai-skills/evan-skills/skills/evan-build ~/.agents/skills/evan-build
```

---

## 快速开始

安装后直接点名技能或用自然语言描述即可，常用复制即用提示词：

| 场景 | 直接复制发送 |
| :--- | :--- |
| **只读根因排查** | `用 evan-plan 查明为什么零值显示为空，只在对话里给结论和方案，不写任何文件。` |
| **制定并冻结分阶段计划** | `用 evan-plan 制定兼容现有接口的修复计划，未决问题一次问我一个并给推荐项。` |
| **双模型独立方案比对** | `用 evan-plan 列出方案 B 可用的模型，等我选定后再独立出稿并用代码证据对比。` |
| **按授权执行单个阶段** | `用 evan-build 执行已冻结计划的第 1 阶段，本地验证并提交后停下汇报。` |
| **单线程连续跑完全部阶段** | `用 evan-build 连续完成已冻结计划的全部阶段和最终核对，不要推送。` |
| **中途受控修订计划** | `用 evan-plan 补充弱网离线验收条件，保留已完成阶段和提交历史。` |
| **跨会话无损恢复进度** | `用 evan-build 核对当前工作区、HEAD 与五行交接快照，继续下一个已授权阶段。` |
| **五维冷静评估 PR 评审意见** | `用 evan-build 先按五维标尺评估这批 PR 审查意见值不值得修，先跟我对齐，不改代码、不回复。` |

---

## 技能架构与参考协议

| 技能 | 核心职责 | 内置参考协议 |
| :--- | :--- | :--- |
| **[`evan-plan`](skills/evan-plan/README_ZH.md)** | 只读源码查证、逐问收敛需求、起草自适应 `PLAN.md`、确认冻结（`FROZEN`）与中途受控修订 | [自适应计划模板](skills/evan-plan/references/plan-template.md) · [冻结计划修订协议](skills/evan-plan/references/revision-protocol.md) · [独立方案 B 协议](skills/evan-plan/references/second-opinion.md) |
| **[`evan-build`](skills/evan-build/README_ZH.md)** | 阶段授权实施、工作区独占写入、按风险分级验证与 OCR、5 行交接快照与 PR 五维分诊收口 | [工作区与审查清单](skills/evan-build/references/build-checklists.md) · [阶段接力协议](skills/evan-build/references/handoff-protocol.md) · [最终验收与 PR 工作流](skills/evan-build/references/pr-workflow.md) |

### 分层规则兼容与开箱独立性

两项技能**开箱即可 100% 独立运行**（自带仓库外计划存储、保护分支另开工作区、高风险动作显式确认等安全默认值），并按以下优先级自然叠加你的本地环境：

1. **你当轮的明确指令**（在宿主安全边界内优先级最高）
2. **项目级规范**（仓库内的 `AGENTS.md`、`CLAUDE.md`、`GEMINI.md` 与 CI 门禁）
3. **本机可选全局规则**（如果你维护了跨 Agent 的 `~/.agents/instructions/CORE.md`，技能会自动继承其中的目录命名与分支约定；不存在时无需任何额外配置）
4. **技能默认值与优雅降级**（如未配置独立 OCR 模型密钥时可降级为 `open-code-review-delegate`，宿主不支持跨模型派发时可生成 `HANDOFF_SECOND_OPINION.md` 交接包）

---

## 开源协议

基于 [MIT License](LICENSE) 开源。
