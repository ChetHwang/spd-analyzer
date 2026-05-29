# spd-analyzer

> 谱位决策法（SPD, Spectrum-Position Decision）分析工具——输入一段业务流程描述，输出每个决策点在「固化 ↔ 流动」智能谱系上的推荐形态方案。

这是一个 [Agent Skill](https://docs.claude.com)。把一个业务流程交给它，它会逐个决策点判断：这一步该用确定性代码、配置规则、Skill 逻辑、AI 推理，还是需要人工介入。适用于任何行业、任何"要决定哪些环节用 AI、用到什么程度"的场景。

## 它解决什么问题

AI 原生系统的常见误区是"到处用 AI"或"凭感觉决定哪里用 AI"。SPD 的核心主张是：**为每个决策点选择智能在固化↔流动谱系上的最优存在形态**。本工具把这套方法论变成可操作、可审计的分析流程。

## 方法论概要

**智能谱系（五形态）**：代码/API → 配置/规则 → Skill 逻辑 → Expert 推理 → 纯对话

**四层架构**：L0 AI 决策层 / L1 业务规则层 / L2 通用计算层 / L3 能力底座

**智能位置三角**（决定每个点落在哪一层）：

| 因素 | 核心问题 |
|------|---------|
| 可穷举性 | 能不能把所有情况写成一张表？ |
| 错误代价 | 判断错了最坏怎样？（含可逆性子维度） |
| 适应性 | 规则多久变一次？ |

**六步流程**：S0 人机角色判定 → S1 拆解决策点 → S2 智能层级定位 → S2.5 数据可行性校验 → S3 判定域划边界 → S4 调用关系选形态 → S5 演进阶段标注。

## 使用方式

在支持 Agent Skills 的环境中安装本目录后，用以下触发词调用：

- **完整分析** — "用 SPD 分析这个流程：……" → 跑完整六步，产出详细报告。
- **快速评估** — "快速评估一下这个流程的 AI 化可行性：……" → 只跑 S0+S1+S2。
- **复审方案** — "用 SPD 复审一下这个现有设计：……" → 反向验证已有架构是否合理。

示例 prompt 见 [`test-prompts.json`](test-prompts.json)，示例分析见 [`references/examples/`](references/examples/)。

## 目录结构

```
spd-analyzer/
├── SKILL.md                  # Skill 入口：触发词、command 路由、核心原则
├── commands/                 # 三个 command 的执行流程
│   ├── analyze.md            #   完整六步分析
│   ├── quick-assess.md       #   快速可行性评估
│   └── review-decision.md    #   复审已有方案
├── references/
│   ├── methodology-summary.md  # 方法论精要
│   ├── scoring-rubric.yml      # 三因素 H/M/L 定量打分量规
│   ├── triangle-mapping.yml    # 三因素→层级全覆盖映射（27 组合）
│   ├── s0-role-matrix.yml      # S0 人机角色判定矩阵
│   ├── s4-form-selector.yml    # S4 承载形态选型表
│   ├── evaluation-card.md      # 业务人员评估卡片
│   └── examples/               # 示例分析
├── shared/output-schema.md   # 输出报告格式规范
├── test-prompts.json         # 示例输入
└── tests/regression.py       # 结构化回归自检
```

## 跨平台兼容性

本 Skill 以 Agent Skill 格式编写，**方法论不依赖任何平台**。以下为各平台使用方式：

| 平台 | 使用方式 | 体验 |
|------|---------|:---:|
| **WorkBuddy** | 原生安装，触发词路由 + 渐进式加载 references | 完整体验 |
| **Claude Code** | 原生安装，`reference_name: spd-analyzer` 加载 | 接近完整 |
| **Cursor / Windsurf** | 粘贴 [`PROMPT.md`](PROMPT.md) 到 `.cursorrules` 或自定义指令 | 单文件版 |
| **GitHub Copilot** | 粘贴 [`PROMPT.md`](PROMPT.md) 到 `.github/copilot-instructions.md` | 单文件版 |
| **Cline / Continue.dev** | 粘贴 [`PROMPT.md`](PROMPT.md) 到对应 rules 文件 | 单文件版 |
| **ChatGPT GPTs / Claude.ai Projects** | 粘贴 [`PROMPT.md`](PROMPT.md) 到 Instructions/Project knowledge | 单文件版 |
| **Gemini Gems / DeepSeek** | 粘贴 [`PROMPT.md`](PROMPT.md) 到系统指令 | 单文件版 |

> **PROMPT.md** 是自包含版本，已将全部 YAML 查表内联。粘贴即用，但无渐进式加载和命令路由。有 Skill 系统的平台优先使用原生版。

### 安装方式

**WorkBuddy**
```bash
# 将 spd-analyzer 目录放入 ~/.workbuddy/skills/ 即可
```

**Claude Code**
```bash
# 将 spd-analyzer 目录放入项目或用户 skills 目录
ln -s /path/to/spd-analyzer ~/.claude/skills/spd-analyzer
```

**其他平台**
复制 [`PROMPT.md`](PROMPT.md) 全文到该平台的系统指令/自定义指令位置。

## 运行测试

```bash
python3 tests/regression.py
```

校验四条核心不变量：27 种因素组合 100% 可定位、错误代价为高时可逆性分流生效、所有 YAML 合法、每条解析规则带 canonical 标记。退出码 0 为通过。

依赖：`pyyaml`（`pip install pyyaml`）。

## License

[MIT](LICENSE)

---

# English

## spd-analyzer

> Spectrum-Position Decision (SPD) analysis tool — feed it a business process description, get back the recommended intelligence form for each decision point along the "fixed ↔ fluid" spectrum.

This is an [Agent Skill](https://docs.claude.com) that works across any industry and any scenario where you need to decide "which steps should use AI, and to what extent."

### What It Solves

A common mistake in AI-native systems is "use AI everywhere" or "decide by gut feeling where to use AI." SPD's core premise: **choose the optimal position on the fixed↔fluid spectrum for each decision point.** This tool operationalizes that methodology into a structured, auditable analysis.

### Methodology Summary

**Intelligence Spectrum (5 forms)**: Code/API → Config/Rules → Skill Logic → Expert Reasoning → Pure Conversation

**Four-layer Architecture**: L0 AI Decision / L1 Business Rules / L2 General Computing / L3 Capability Base

**Intelligence Position Triangle** (determines which layer each point belongs to):

| Factor | Core Question |
|--------|--------------|
| Enumerability | Can all cases be written into a single table? |
| Error Cost | What's the worst-case consequence of getting it wrong? (includes reversibility sub-dimension) |
| Adaptability | How often do the rules change? |

**Six-step Process**: S0 Human-AI Role Assessment → S1 Decision Point Decomposition → S2 Intelligence Layer Positioning → S2.5 Data Feasibility Check → S3 Decision Domain Boundary Drawing → S4 Form Selection & Orchestration → S5 Evolution Stage Annotation

### Usage

After installation in an Agent Skills-compatible environment, invoke via trigger words:

- **Full analysis** — "Run SPD analysis on this process: ..."
- **Quick assess** — "Quickly assess the AI feasibility of this process: ..." (S0+S1+S2 only)
- **Review architecture** — "Use SPD to review this existing design: ..."

### Cross-Platform Compatibility

This Skill uses the Agent Skills format, but its methodology is platform-agnostic.

| Platform | Method | Experience |
|----------|--------|:---:|
| **WorkBuddy** | Native install, trigger word routing + progressive reference loading | Full |
| **Claude Code** | Native install via `reference_name: spd-analyzer` | Near-full |
| **Cursor / Windsurf** | Paste [`PROMPT.md`](PROMPT.md) into `.cursorrules` or custom instructions | Standalone |
| **GitHub Copilot** | Paste [`PROMPT.md`](PROMPT.md) into `.github/copilot-instructions.md` | Standalone |
| **Cline / Continue.dev** | Paste [`PROMPT.md`](PROMPT.md) into rules file | Standalone |
| **ChatGPT GPTs / Claude.ai Projects** | Paste [`PROMPT.md`](PROMPT.md) into Instructions/Project knowledge | Standalone |
| **Gemini Gems / DeepSeek** | Paste [`PROMPT.md`](PROMPT.md) into system prompt | Standalone |

> **PROMPT.md** is the self-contained version with all YAML lookup tables inlined. Paste-and-go, but lacks progressive loading and command routing. Platforms with Skill systems should prefer the native version.

### Installation

**WorkBuddy**
```bash
# Place spd-analyzer directory under ~/.workbuddy/skills/
```

**Claude Code**
```bash
# Place spd-analyzer directory under project or user skills directory
ln -s /path/to/spd-analyzer ~/.claude/skills/spd-analyzer
```

**Other Platforms**
Copy the full content of [`PROMPT.md`](PROMPT.md) to the platform's system instruction / custom instruction location.

### Directory Structure

```
spd-analyzer/
├── SKILL.md                  # Entry: trigger words, command routing, core principles
├── PROMPT.md                 # Self-contained version for paste-anywhere use
├── commands/
│   ├── analyze.md            #   Full six-step analysis
│   ├── quick-assess.md       #   Quick feasibility assessment
│   └── review-decision.md    #   Review existing architecture
├── references/
│   ├── methodology-summary.md
│   ├── scoring-rubric.yml      # Three-factor H/M/L scoring rubric
│   ├── triangle-mapping.yml    # Three-factor → layer mapping (27 combinations)
│   ├── s0-role-matrix.yml      # S0 human-AI role matrix
│   ├── s4-form-selector.yml    # S4 form selection table
│   ├── evaluation-card.md      # Business stakeholder evaluation card
│   └── examples/
├── shared/output-schema.md   # Output report format specification
├── test-prompts.json         # Example inputs
└── tests/regression.py       # Structured regression self-check
```

### Running Tests

```bash
python3 tests/regression.py
```

Validates four core invariants: 27 factor combinations 100% mappable, reversibility routing effective when error cost is high, all YAML valid, every resolution rule carries a canonical flag. Exit code 0 = pass.

Dependency: `pyyaml` (`pip install pyyaml`).

### License

[MIT](LICENSE)
