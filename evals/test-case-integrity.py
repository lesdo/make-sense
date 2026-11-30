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
        self.assertEqual(len(found), 22)


    def test_C20_fixture_exists_and_is_explicitly_synthetic(self):
        fixture = ROOT / "evals/fixtures/C20-engineering-input.md"
        self.assertTrue(fixture.exists())
        content = fixture.read_text(encoding="utf-8")
        self.assertIn("合成数据", content)
        self.assertIn("0.288 m³", content)

    def test_readme_has_no_literal_escape_or_duplicate_rights_entry(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertNotIn("\\n", readme)
        rows = [line for line in readme.splitlines() if line.startswith("- ") and "RIGHTS-AND-LICENSING.md" in line]
        self.assertEqual(len(rows), 1)

    def test_references_have_explicit_load_conditions(self):
        for name in ("uncertainty-diagnosis.md", "self-correction.md", "exploration-methods.md"):
            content = (ROOT / "references" / name).read_text(encoding="utf-8")
            self.assertIn("何时加载本文", content)

    def test_version_manifest_and_frontmatter_contract(self):
        self.assertEqual((ROOT / "VERSION").read_text(encoding="utf-8").strip(), "0.3.0")
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        front = skill.split("---", 2)[1]
        self.assertIn("name:", front)
        self.assertIn("description:", front)
        self.assertNotIn("version:", front)


    def test_cold_start_packet_has_all_prompts_without_answer_labels(self):
        packet = (ROOT / "evals/cold-start-execution-cases.md").read_text(encoding="utf-8")
        self.assertEqual(len(re.findall(r"^### T\d{2}$", packet, re.M)), 26)
        self.assertEqual(len(re.findall(r"^### C\d{2}$", packet, re.M)), 22)
        self.assertNotIn("**强表现：**", packet)
        self.assertNotIn("**失败表现：**", packet)
        self.assertNotIn("唯一首轮预期", packet)

    def test_cold_start_runbook_excludes_evaluation_material_from_runtime(self):
        runbook = (ROOT / "evals/cold-start-runbook.md").read_text(encoding="utf-8")
        self.assertIn("不要把 evals/", runbook)
        self.assertIn("Skill 加载状态无法核验", runbook)
        self.assertIn("答案键", runbook)


    def test_all_attachment_dependent_cases_have_fixtures(self):
        fixtures = [
            "T05-vendor-brochure.md",
            "T06-document-a.md",
            "T06-document-b.md",
            "T07-project-records.md",
            "T19-lab-and-site-records.md",
            "T24-engineering-input.md",
            "T25-construction-package.md",
            "C20-engineering-input.md",
            "C22-tool-stub.md",
        ]
        for name in fixtures:
            self.assertTrue((ROOT / "evals/fixtures" / name).exists(), name)
        packet = (ROOT / "evals/cold-start-execution-cases.md").read_text(encoding="utf-8")
        for name in fixtures:
            self.assertIn(name, packet)
        self.assertNotIn("普帕尔仓", packet)

    def test_domain_boundary_and_rights_notice_exist(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        rights = (ROOT / "RIGHTS-AND-LICENSING.md").read_text(encoding="utf-8")
        self.assertIn("领域职责与协作边界", skill)
        self.assertIn("不构成许可证", rights)
        self.assertFalse((ROOT / "LICENSE").exists())

if __name__ == "__main__":
    unittest.main(verbosity=2)
