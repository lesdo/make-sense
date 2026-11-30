#!/usr/bin/env python3
"""检查触发案例标签唯一性及 T/C 映射一致性。"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def rows(path, prefix):
    found = {}
    for line in (ROOT / path).read_text(encoding="utf-8").splitlines():
        if not line.startswith("| "):
            continue
        cells = [x.strip() for x in line.strip("|").split("|")]
        if len(cells) < 3 or not re.fullmatch(prefix + r"\d{2}", cells[0]):
            continue
        found[cells[0]] = cells
    return found

class CaseIntegrityTests(unittest.TestCase):
    def test_trigger_cases_have_one_unambiguous_mode(self):
        cases = rows("evals/trigger-cases.md", "T")
        self.assertEqual(len(cases), 26)
        for case_id, cells in cases.items():
            self.assertIn(cells[2], {"normal", "clarify", "explore"}, case_id)
            self.assertNotIn("/", cells[2], case_id)
            self.assertNotIn("视情况", cells[2], case_id)

    def test_mapping_matches_trigger_case_ids_and_modes(self):
        trigger = rows("evals/trigger-cases.md", "T")
        mapping = rows("evals/case-mapping.md", "T")
        self.assertEqual(set(trigger), set(mapping))
        for case_id in trigger:
            self.assertEqual(trigger[case_id][2], mapping[case_id][1], case_id)

    def test_capability_cases_and_mapping_cover_same_ids(self):
        content = (ROOT / "evals/capability-cases.md").read_text(encoding="utf-8")
        mapping = rows("evals/case-mapping.md", "C")
        found = set(re.findall(r"^## (C\d{2})[｜|]", content, re.M))
        self.assertEqual(found, set(mapping))
        self.assertEqual(len(found), 21)

    def test_domain_boundary_and_rights_notice_exist(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        rights = (ROOT / "RIGHTS-AND-LICENSING.md").read_text(encoding="utf-8")
        self.assertIn("领域职责与协作边界", skill)
        self.assertIn("不构成许可证", rights)
        self.assertFalse((ROOT / "LICENSE").exists())

if __name__ == "__main__":
    unittest.main(verbosity=2)
