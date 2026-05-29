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

## 运行测试

```bash
python3 tests/regression.py
```

校验四条核心不变量：27 种因素组合 100% 可定位、错误代价为高时可逆性分流生效、所有 YAML 合法、每条解析规则带 canonical 标记。退出码 0 为通过。

依赖：`pyyaml`（`pip install pyyaml`）。

## License

[MIT](LICENSE)
