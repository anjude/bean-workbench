"""验证工作台 skill 命名检查会发现真实违规。"""

import importlib.util
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "check-workbench.py"
spec = importlib.util.spec_from_file_location("check_workbench", SCRIPT)
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


class SkillNamingTest(unittest.TestCase):
    def test_valid_and_invalid_skills(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            skills = root / ".agents" / "skills"
            for name, content in {
                "tools-valid": "---\nname: tools-valid\n---\n",
                "tools-mismatch": "---\nname: tools-other\n---\n",
                "badname": "---\nname: badname\n---\n",
                "tools-no-name": "---\ndescription: x\n---\n",
            }.items():
                path = skills / name
                path.mkdir(parents=True)
                (path / "SKILL.md").write_text(content, encoding="utf-8")
            (skills / "tools-no-file").mkdir()

            problems = checker.check_skill_naming(root)
            self.assertEqual(len(problems), 4, problems)
            for name in ("tools-mismatch", "badname", "tools-no-name", "tools-no-file"):
                self.assertTrue(any(name in problem for problem in problems), name)
            self.assertFalse(any("tools-valid" in problem for problem in problems))


if __name__ == "__main__":
    unittest.main()
