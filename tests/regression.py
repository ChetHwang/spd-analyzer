#!/usr/bin/env python3
"""SPD-analyzer 结构化回归自检。

校验映射的核心不变量，保证后续修改规则时不破坏「精确、确定、可审计」的目标：
  1. 所有 reference YAML 合法可解析。
  2. 三因素 27 种 H/M/L 组合 100% 可定位（无表外）。
  3. error_cost=high 时可逆性二级分流生效（不可逆→事前人审 / 可逆→事后审核），
     且无锚点短路掉该分流。
  4. 每条解析规则带 canonical 标记（论文原文层级 vs 工程扩展）。

用法：  python3 tests/regression.py
退出码 0 = 全部通过，1 = 有失败。
"""
import os
import sys

try:
    import yaml
except ImportError:
    sys.exit("需要 pyyaml：pip install pyyaml")

REF = os.path.join(os.path.dirname(__file__), "..", "references")
X = {"H": "high", "M": "medium", "L": "low"}


def load(name):
    with open(os.path.join(REF, name), encoding="utf-8") as f:
        return yaml.safe_load(f)


def resolve(m, en, ec, ad, rev=None):
    en, ec, ad = X[en], X[ec], X[ad]
    for a in m["anchors"]:
        if (a["enumerability"] == en
                and (a["error_cost"] in ("any", ec))
                and a["adaptability"] == ad):
            return ("anchor", str(a["level"]))
    for r in sorted(m["resolution_rules"], key=lambda r: r["priority"]):
        vals = {"enumerability": en, "error_cost": ec,
                "adaptability": ad, "reversibility": rev}
        if all(vals[k] == v for k, v in r["when"].items()):
            return (f"P{r['priority']}", str(r["level"]))
    return (None, None)


def main():
    failures = []

    # 1. YAML 合法
    for f in ("triangle-mapping.yml", "scoring-rubric.yml",
              "s0-role-matrix.yml", "s4-form-selector.yml"):
        try:
            load(f)
        except Exception as e:  # noqa: BLE001
            failures.append(f"YAML 解析失败 {f}: {e}")
    if failures:
        return report(failures)

    m = load("triangle-mapping.yml")

    # 2. 27 组合全覆盖
    for en in "HML":
        for ec in "HML":
            for ad in "HML":
                src, lv = resolve(m, en, ec, ad, "irreversible")
                if lv is None:
                    failures.append(f"组合未覆盖: enum={en} err={ec} adapt={ad}")

    # 3. 可逆性二级分流生效
    irr = resolve(m, "L", "H", "H", "irreversible")[1]
    rev = resolve(m, "L", "H", "H", "reversible")[1]
    if not (irr and "事前" in irr):
        failures.append(f"不可逆高风险应为事前人审，实际: {irr}")
    if not (rev and "事后" in rev):
        failures.append(f"可逆高风险应为事后审核，实际: {rev}")
    if irr == rev:
        failures.append("可逆性未产生分流（被锚点短路？）")

    # 4. 每条规则带 canonical 标记
    for r in m["resolution_rules"]:
        if "canonical" not in r:
            failures.append(f"规则 P{r['priority']} 缺少 canonical 标记")

    return report(failures)


def report(failures):
    if failures:
        print("FAIL:")
        for f in failures:
            print("  -", f)
        return 1
    print("PASS: 映射全覆盖 / 可逆性分流生效 / YAML 合法 / canonical 完整")
    return 0


if __name__ == "__main__":
    sys.exit(main())
