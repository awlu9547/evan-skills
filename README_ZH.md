<div align="center">
  <p>
    <img src="assets/readme-banner-cn.jpg" alt="Evan Skills：工程化 AI Agent 工作流" width="100%">
  </p>
  <p>
    <a href="LICENSE"><img alt="License" src="https://img.shields.io/badge/license-MIT-2ea44f"></a>
    <a href="#3-安装"><img alt="Install" src="https://img.shields.io/badge/install-Claude%20Code%20%7C%20Codex%20%7C%20Pi-111827"></a>
    <a href="#4-技能索引"><img alt="Skills" src="https://img.shields.io/badge/skills-2-0ea5e9"></a>
    <a href="README.md"><img alt="Language" src="https://img.shields.io/badge/language-%E4%B8%AD%E6%96%87%20%7C%20English-1f6feb"></a>
  </p>
  <p>
    <a href="#2-快速开始">快速开始</a>
    · <a href="#3-安装">立即安装</a>
    · <a href="#4-技能索引">技能索引</a>
    · <a href="#5-运行依赖与环境适配">环境适配</a>
    · <a href="#6-开源协议">MIT 协议</a>
    · <a href="README.md">English</a>
  </p>
</div>

---

用两项技能把需求变成可验收的本地提交。**`evan-plan` 负责查证和制定计划，`evan-build` 只执行你授权的阶段。** 两者通过仓库外的 `PLAN.md` 交接，确认计划不等于授权开工。

## 目录

- [1. 工作流理念](#1-工作流理念)
- [2. 快速开始](#2-快速开始)
- [3. 安装](#3-安装)
  - [3.1 `npx skills` 安装方式](#31-npx-skills-安装方式)
  - [3.2 Claude Code 安装方式](#32-claude-code-安装方式)
  - [3.3 Codex 安装方式](#33-codex-安装方式)
  - [3.4 Pi 与其他 Agent 场景](#34-pi-与其他-agent-场景)
- [4. 技能索引](#4-技能索引)
- [5. 运行依赖与环境适配](#5-运行依赖与环境适配)
- [6. 开源协议](#6-开源协议)

## 1. 工作流理念

1. **先查证，再提问。** 核对 Git 基准、实际调用链和测试缺口，在已有权限内按需并行调研。只问会影响方案的未决事项，一次一问并给出推荐。默认只出一版；有明显取舍或你主动要求时，才考虑经授权的[独立方案 B](skills/evan-plan/references/second-opinion.md)。
2. **按任务写计划。** [自适应模板](skills/evan-plan/references/plan-template.md)不按文件数分档。每阶段写明范围、风险和可观察的验收例子，例如“数值为 0 → 显示 0；数据缺失 → 显示 —”。确认后从 `DRAFT` 转为 `FROZEN`，另行授权开工。
3. **分开决定何时停、谁来做。** 选择逐阶段确认或连续执行，再选择单线程或授权接力。每阶段只有一个写入负责人，完成验证、审查和本地提交后回写提交号与交接快照。接力时由主 Agent 核验结果。
4. **按风险审查。** 每阶段都做必要验证和针对性自查，高风险阶段另做 Open Code Review（OCR）。最终交付前审查完整分支；只有基准、完整差异和验收范围均相同，且已有完整 OCR 证据、无未解决阻塞项时才复用。多次局部审查不能拼成整分支审查。
5. **保留历史，单独授权发布。** 范围、契约或验收变化时转入 [`REVISING`](skills/evan-plan/references/revision-protocol.md)，只修订受影响部分，确认后重新冻结。新增阶段不继承原授权。同步、推送、PR 操作和清理需分别确认。

## 2. 快速开始

安装完成后，在任务描述中直接点名技能或自然触发即可。下面这些提示词可以直接复制使用：

| 想做什么 | 直接这样说 |
|---|---|
| 只读调研 | `用 evan-plan 查明为什么零值显示为空，只在对话里给方案，不写文件。` |
| 制定计划 | `用 evan-plan 制定修复计划，保留现有接口。需要我决定时一次问一个问题。` |
| 对比两版方案 | `用 evan-plan 列出方案 B 可用的模型，等我选定后再独立出稿并对比证据。` |
| 执行一个阶段 | `用 evan-build 执行已冻结计划的第 2 阶段，本地提交后停下汇报。` |
| 连续执行 | `用 evan-build 单线程完成已冻结计划的全部阶段和最终验收，不推送。` |
| 修订计划 | `用 evan-plan 增加离线场景的验收要求，保留已完成阶段和提交记录。` |
| 中断后继续 | `用 evan-build 核对工作区、HEAD 和交接快照，继续下一个已授权阶段。` |
| 处理 PR 反馈 | `用 evan-build 核实这批评审意见，先给修复建议，不回复评论或推送。` |

## 3. 安装

`evan-skills` 按照标准 `skills/<skill-name>/SKILL.md` 结构组织，每个子目录都是独立可安装的技能单元。

### 3.1 `npx skills` 安装方式

需要先安装 [Node.js 18 或更高版本](https://nodejs.org/)。先查看仓库中可安装的技能列表：

```bash
npx skills add awlu9547/evan-skills --list
```

安装全部技能到全局（推荐）：

```bash
npx skills add awlu9547/evan-skills --global --skill '*' --yes
```

如果只为当前项目安装或只选单个技能，可按需调整参数：

```bash
npx skills add awlu9547/evan-skills --skill evan-plan --yes
npx skills add awlu9547/evan-skills --skill evan-build --yes
```

### 3.2 Claude Code 安装方式

可以使用上面的 `npx skills` 命令直接安装，也可以保留稳定本地 clone 后软链接到 `~/.claude/skills/`：

```bash
git clone https://github.com/awlu9547/evan-skills.git ~/ai-skills/evan-skills
mkdir -p ~/.claude/skills
ln -s ~/ai-skills/evan-skills/skills/evan-plan ~/.claude/skills/evan-plan
ln -s ~/ai-skills/evan-skills/skills/evan-build ~/.claude/skills/evan-build
```

后续更新只需在本地仓库目录执行 `git pull`。

### 3.3 Codex 安装方式

同样支持通过 `npx skills` 安装，或 clone 后软链接至 `~/.codex/skills/`：

```bash
git clone https://github.com/awlu9547/evan-skills.git ~/ai-skills/evan-skills
mkdir -p ~/.codex/skills
ln -s ~/ai-skills/evan-skills/skills/evan-plan ~/.codex/skills/evan-plan
ln -s ~/ai-skills/evan-skills/skills/evan-build ~/.codex/skills/evan-build
```

安装完成后开启新会话即可通过 `$evan-plan` 或 `$evan-build` 调用。

### 3.4 Pi 与其他 Agent 场景

如果你使用 Pi、OpenCode 等兼容 Agent Skills 规范的工具，可将完整技能目录复制或软链接到对应技能目录（例如 `~/.agents/skills/` 或 `~/.pi/agent/skills/`）：

```bash
mkdir -p ~/.agents/skills
cp -R ~/ai-skills/evan-skills/skills/evan-plan ~/.agents/skills/
cp -R ~/ai-skills/evan-skills/skills/evan-build ~/.agents/skills/
```

## 4. 技能索引

| 技能 | 状态 | 一句话用途 | 典型触发词 | 详情 |
|---|---|---|---|---|
| [`evan-plan`](skills/evan-plan/README_ZH.md) | `Stable` | 查证需求，制定、冻结或修订计划 | 出方案、修订计划 | [计划模板](skills/evan-plan/references/plan-template.md) |
| [`evan-build`](skills/evan-build/README_ZH.md) | `Stable` | 按授权实施、验证、审查与本地提交 | 执行第 N 阶段、继续开发 | [验证与审查](skills/evan-build/references/build-checklists.md) |

## 5. 运行依赖与环境适配

需要 Git、能读取技能目录的 Agent 和项目所需的验证工具。技能引用的本机共享规则 `~/.agents/instructions/CORE.md` 不随仓库分发。若没有该文件，请明确仓库外的计划路径及分支、工作区和审批约定。严格只读时不刷新远端、不写计划或指针。

| 场景 | 使用条件 | 条件不满足时 |
|---|---|---|
| 读取已有计划 | 指定绝对路径，或使用工作区的 `evan-plan-ref` 指针 | 按实际宿主查找；无法唯一定位就询问。旧计划无需转换，缺失授权不推断为同意 |
| 独立方案 B | 用户同意且宿主支持跨模型派发 | 由你选择单方案或生成交接材料，不自动外发 |
| [阶段接力](skills/evan-build/references/handoff-protocol.md) | 授权覆盖本阶段，宿主支持指定工作区、独占写入和结果回传 | 仅已授权接力且确认未启动、计划允许降级、工作区安全、主 Agent 有实施权限时才自动改为单线程；状态不明先暂停核实 |
| [必需的 OCR](skills/evan-build/references/build-checklists.md) | `open-code-review` 使用本机 `ocr` CLI 和已配置的模型 | 原生审查不可用时尝试 `open-code-review-delegate`（仍需 CLI）；必要覆盖不完整则标记阻塞 |
| [最终验收与 PR 反馈](skills/evan-build/references/pr-workflow.md) | 核对目标分支、冲突和必要检查，区分本地完成与已发布 | 未核实的项目明确标注；本地 CI 不替代远端必需检查 |

## 6. 开源协议

本项目基于 [MIT License](LICENSE) 开源。
