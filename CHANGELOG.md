# CHANGELOG

## [1.1.0]

跨平台适配版本。

- SKILL.md 新增 `reference_name` 字段，原生兼容 Claude Code 的 Skill 加载机制。
- 新增 `PROMPT.md`：自包含单文件版，内嵌全部 YAML 查表（三角映射、打分量规、角色矩阵、形态选型表），可直接粘贴到任意 AI 平台（Cursor/Windsurf/Copilot/GPTs/Claude.ai/Gemini/DeepSeek 等）使用。
- README.md 新增平台兼容性对照表 + 完整英文版（含安装指引）。

## [1.0.0]

首个发布版本。

- 谱位决策法（SPD）六步分析流程（S0–S5），3 个 command：`analyze` / `quick-assess` / `review-decision`。
- 三因素定量打分量规（`scoring-rubric.yml`）：可穷举性 / 错误代价 / 适应性，各含 H/M/L 定量锚点与边界带。
- 三因素→层级全覆盖映射（`triangle-mapping.yml`）：5 个锚点 + 12 条优先级规则，覆盖全部 27 种组合；错误代价为高时按可逆性二级分流（不可逆→事前人审，可逆→事后审核+回滚）；扩展层级显式标注。
- 边界策略：打分落入边界带时输出「主推荐 + 备选 + 重评触发条件」。
- 结构化输出 schema、S0 角色矩阵、S4 形态选型表、评估卡片、2 个示例分析。
- 回归自检脚本 `tests/regression.py`：校验映射全覆盖、可逆性分流生效、YAML 合法。
