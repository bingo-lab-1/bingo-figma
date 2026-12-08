"""校验.py 的测试：python3 -m unittest discover -s 规范 -p 'test_*.py'"""

import importlib.util
import tempfile
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location("validator", Path(__file__).with_name("校验.py"))
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)

VALID = """# 兑换码

玩家输入兑换码领取奖励。

| 项目 | 内容 |
| --- | --- |
| 文档状态 | 已定稿 |
| 文档负责人 | @Valliam |
| Jira | 无 |
| 玩家端入口 | `/redemption-code` |
| 后台入口 | **活动管理 > 兑换码管理** |
| 核对基线 | 2026-12-07；玩家端 feat/us-ui-dev@52552bff |

## 目标

- 让运营用兑换码发放奖励。

## 背景

运营在社群发放兑换码。

## 前提

- 玩家已登录。

## 需求

| 编号 | 标题 | 用户故事 | 重要性 | 说明 |
| --- | --- | --- | --- | --- |
| R1 | 领取奖励 | 作为玩家，我想输入兑换码，以便领取奖励 | 必须 | 无 |

### R1 领取奖励

玩家输入有效兑换码后，系统发放奖励。

## 交互与界面

### 页面与入口

| 页面或弹窗 | 入口 | 内容 |
| --- | --- | --- |
| 兑换页 | 活动中心 | 输入框和按钮 |

### 状态

| 状态 | 出现条件 | 界面表现 |
| --- | --- | --- |
| 未登录 | 玩家未登录 | 显示“请先登录” |

### 文案

| 位置 | 文案 | 出现条件 |
| --- | --- | --- |
| 按钮 | “Redeem” | 始终 |

## 问题与结论

| 问题 | 结论 |
| --- | --- |
| 兑换码是否区分大小写 | 未决定 |

## 不做

无。
"""

README = "# 仓库\n\n- [兑换码](功能/活动/兑换码/README.md)\n"


class ValidatorTest(unittest.TestCase):
    def run_on(self, doc: str, readme: str = README) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text(readme, encoding="utf-8")
            path = root / "功能/活动/兑换码/README.md"
            path.parent.mkdir(parents=True)
            path.write_text(doc, encoding="utf-8")
            return validator.validate(root)

    def test_valid_document_passes(self):
        self.assertEqual(self.run_on(VALID), [])

    def test_sections_must_follow_the_template(self):
        problems = self.run_on(VALID.replace("## 前提", "## 假设前提"))
        self.assertTrue(any("二级标题应依次为" in p for p in problems))

    def test_requirement_numbers_and_details_must_match(self):
        problems = self.run_on(VALID.replace("### R1 领取奖励", "### R2 领取奖励"))
        self.assertTrue(any("### R<编号> <标题>" in p for p in problems))

    def test_importance_has_three_levels(self):
        problems = self.run_on(VALID.replace("| 必须 |", "| 高 |"))
        self.assertTrue(any("重要性" in p for p in problems))

    def test_banned_words_outside_quotes_fail(self):
        problems = self.run_on(VALID.replace("玩家输入有效兑换码后", "请玩家输入有效兑换码后"))
        self.assertTrue(any("不用“请”" in p for p in problems))

    def test_waiting_for_confirmation_is_not_undecided(self):
        self.assertEqual(self.run_on(VALID.replace("运营在社群发放兑换码。", "兑换后等待确认。")), [])

    def test_quoted_interface_copy_is_exempt(self):
        self.assertEqual(self.run_on(VALID.replace("“Redeem”", "“请输入兑换码”")), [])

    def test_undecided_only_in_questions(self):
        problems = self.run_on(VALID.replace("运营在社群发放兑换码。", "规则未决定。"))
        self.assertTrue(any("未决定" in p for p in problems))

    def test_missing_space_between_chinese_and_latin(self):
        problems = self.run_on(VALID.replace("运营在社群发放兑换码。", "运营在Discord发放兑换码。"))
        self.assertTrue(any("加空格" in p for p in problems))

    def test_feature_map_must_list_every_document(self):
        problems = self.run_on(VALID, readme="# 仓库\n")
        self.assertTrue(any("功能地图" in p for p in problems))

    def test_broken_link_fails(self):
        problems = self.run_on(VALID.replace("无。\n", "- 见[说明](不存在.md)。\n"))
        self.assertTrue(any("链接目标不存在" in p for p in problems))


if __name__ == "__main__":
    unittest.main()
