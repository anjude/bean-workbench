import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/resolve_task.py'


class ResolveTaskReplay(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        for path in ['task/daily/QA11_alpha', 'task/daily/QA12_alphabet',
                     'task/projects/archive/dev-flow/QA13_old', 'task/projects/QA15_project',
                     'task/projects/archive/workbench/QA16_archive', 'task/workbench']:
            folder = self.root / path
            folder.mkdir(parents=True)
            (folder / 'README.md').write_text('# 测试任务')
        (self.root / 'task/registry.md').write_text(
            '## 热任务\n| QA11 第一项 | `task/daily/QA11_alpha/` |\n'
            '| QA12 第二项 | `task/daily/QA12_alphabet/` |\n## 冷任务\n')

    def tearDown(self):
        self.temp.cleanup()

    def resolve(self, query):
        out = subprocess.run([sys.executable, str(SCRIPT), '--root', str(self.root)],
                             input=query, capture_output=True, text=True, check=True)
        return json.loads(out.stdout)

    def test_unique_ambiguous_and_missing(self):
        self.assertEqual(self.resolve('QA11')['candidates'][0]['path'], 'task/daily/QA11_alpha')
        self.assertEqual(self.resolve('alpha')['status'], 'ambiguous')
        self.assertEqual(len(self.resolve('alpha')['candidates']), 2)
        self.assertEqual(self.resolve('missing')['status'], 'not_found')
        self.assertEqual(self.resolve('')['status'], 'missing')
        self.assertEqual(self.resolve('QA13')['candidates'][0]['title'], 'QA13_old')
        self.assertEqual(self.resolve('QA15')['candidates'][0]['path'], 'task/projects/QA15_project')
        self.assertEqual(self.resolve('QA16')['candidates'][0]['path'], 'task/projects/archive/workbench/QA16_archive')
        self.assertEqual(self.resolve('workbench')['candidates'][0]['title'], 'workbench')

    def test_paths_and_boundary(self):
        self.assertEqual(self.resolve('task/daily/QA11_alpha/README.md')['status'], 'unique')
        self.assertEqual(self.resolve('task/daily/missing')['status'], 'not_found')
        self.assertEqual(self.resolve('task/../../outside')['status'], 'outside')
        outside = self.root / 'outside'
        outside.mkdir()
        (outside / 'README.md').write_text('# 外部')
        link = self.root / 'task/daily/QA14_link'
        link.symlink_to(outside, target_is_directory=True)
        self.assertEqual(self.resolve('task/daily/QA14_link')['status'], 'outside')


if __name__ == '__main__':
    unittest.main()
