import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/todos.py'


class TodoReplay(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.db = Path(self.temp.name) / 'todos.sqlite3'

    def tearDown(self):
        self.temp.cleanup()

    def run_cli(self, *args, data=None, raw=False):
        result = subprocess.run([sys.executable, str(SCRIPT), '--db', str(self.db), *args],
                                input=json.dumps(data, ensure_ascii=False) if data is not None else None,
                                capture_output=True, text=True, check=True)
        return result.stdout if raw else json.loads(result.stdout)

    def test_help_and_empty_capture_do_not_write(self):
        self.assertEqual(self.run_cli('list'), [])
        self.assertEqual(self.run_cli('capture', data=[]), [])
        self.assertFalse(self.db.exists())

    def test_capture_and_archive(self):
        self.assertEqual(self.run_cli('add', '核对资料')['todo']['id'], 'T1')
        def action(text, **changes):
            return dict(text=text, explicit=True, state='pending', owner='self', kind='action') | changes
        candidates = [action('核对资料'), action('确认路线'), action('确认路线'),
                      action('示例', kind='example'), action('建议', explicit=False),
                      action('已完成', state='done'), action('已取消', state='cancelled'),
                      action('别人负责', owner='other')]
        result = self.run_cli('capture', data=candidates)
        self.assertEqual([r['added'] for r in result], [False, True, False])
        self.assertEqual(len(self.run_cli('list')), 2)
        self.assertIsNotNone(self.run_cli('done', 'T2')['completed'])
        self.assertEqual(len(self.run_cli('list')), 1)

    def test_sanitized_conversation_replay(self):
        # 脱敏会话由 Agent 判断行动后，按 Skill 约定传入候选。
        conversation = [
            ('用户', '请把确认样稿记下来，我明天跟进。'),
            ('助手', '例如也可以整理封面。'),
            ('用户', '封面已经完成。另一个由同事负责。'),
            ('用户', '#capture'),
        ]
        self.assertEqual(conversation[-1][1], '#capture')
        candidate = {'text': '确认样稿', 'explicit': True, 'state': 'pending',
                     'owner': 'self', 'kind': 'action'}
        first = self.run_cli('capture', data=[candidate])
        second = self.run_cli('capture', data=[candidate])
        self.assertTrue(first[0]['added'])
        self.assertFalse(second[0]['added'])
        self.assertEqual([r['text'] for r in self.run_cli('list')], ['确认样稿'])

    def test_plan_dates_and_sources(self):
        self.run_cli('add', '逾期', '--due', '2026-12-14', '--ref', 'QB81')
        self.run_cli('add', '今天', '--due', '2026-12-15')
        self.run_cli('add', '无日期')
        self.run_cli('add', '未来', '--due', '2026-12-16')
        plan = self.run_cli('plan', '--date', '2026-12-15', '--sources', '-', data=[
            {'text': '逾期', 'due': '2026-12-14', 'ref': '交接'},
            {'text': '任务行动', 'ref': 'QBK1'},
            {'text': '未来来源', 'due': '2026-12-16'}])
        self.assertEqual(plan['overdue'][0]['sources'], ['QB81', '交接'])
        self.assertEqual([r['text'] for r in plan['today']], ['今天'])
        self.assertEqual([r['text'] for r in plan['undated']], ['无日期', '任务行动'])
        self.assertIn('task/workbench/README.md', [r['readme'] for r in plan['task_sources']])


if __name__ == '__main__':
    unittest.main()
