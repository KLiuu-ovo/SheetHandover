"""按报告 §4 和图 4 的顺序，把每次运行归到首个失分环节。"""


def classify(state, g):
    if state != "submitted":
        if g is not None:
            raise ValueError("未提交的运行不能附带评分明细")
        return {
            "no_submission": "未提交", "invalid_artifact": "交付校验失败",
            "environment_error": "环境故障", "turn_limit": "预算耗尽",
            "context_limit": "预算耗尽", "output_limit": "预算耗尽",
            "deadline": "预算耗尽",
        }[state]
    if "structure" in g:  # 建模。original 表示原始场景，源表保护属于 structure。
        fixed = g["structure"]
        scenes = [s["passed"] for s in g["cases"]]
        if fixed and g["original"] != scenes[0]:
            raise ValueError("建模原始场景与明细不一致")
    elif "worlds" in g:  # 决策
        fixed = not g["scope_errors"]
        scenes = [not g["worlds"][str(i)]["failures"] for i in range(len(g["worlds"]))]
    else:  # 补全、审计和维护
        tests = g.get("checkpoints", {}).get("scenarios", {})
        fixed = bool(tests)
        scenes = [tests[k]["passed"] == tests[k]["checked"]
                  for k in sorted(tests, key=lambda k: k != "base")]
    if not fixed:
        result = "固定约束不符"
    elif not scenes or not scenes[0]:
        result = "原始场景不符"
    elif not all(scenes):
        result = "变更场景失效"
    else:
        result = "通过"
    if int(g.get("score", g.get("passed"))) != int(result == "通过"):
        raise ValueError("评分与分项检查不一致")
    return result
