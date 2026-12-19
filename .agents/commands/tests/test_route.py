import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
ROUTE = HERE / 'route.py'


class CommandReplay(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.index = Path(self.temp.name) / 'index.yaml'
        self.original = (HERE / 'index.yaml').read_text()
        self.index.write_text(self.original)

    def tearDown(self):
        self.temp.cleanup()

    def call(self, operation, value='', *args, ok=True):
        result = subprocess.run([sys.executable, str(ROUTE), operation, '--index', str(self.index), *args],
                                input=value, text=True, capture_output=True)
        if ok:
            self.assertEqual(result.returncode, 0, result.stderr)
            return result.stdout.strip()
        self.assertNotEqual(result.returncode, 0)
        return result.stderr

    def route(self, message):
        return json.loads(self.call('route', message))

    def test_menu_and_exact_routes(self):
        menu = self.route('#')['commands']
        self.assertEqual([c['usage'] for c in menu],
                         ['#', '#command [范围]', '#todo [内容]', '#capture [范围]', '#done 编号', '#enter 任务'])
        self.assertTrue(all(c['description'] and c['example'] for c in menu))
        self.assertEqual(self.route('#todo')['action'], 'todo')
        routed = self.route('#todo 核对 #done T3')
        self.assertEqual((routed['action'], routed['argument']), ('todo', '核对 #done T3'))
        self.assertEqual(self.route('#capture 最近讨论')['argument'], '最近讨论')
        self.assertEqual(self.route('#done T3')['action'], 'done')
        self.assertEqual(self.route('#done')['handler'], 'usage')
        self.assertEqual(self.route('#done 错误')['handler'], 'usage')
        self.assertEqual(self.route('#enter')['handler'], 'usage')
        enter = self.route('#enter QBK1 #todo')
        self.assertEqual((enter['skill'], enter['action'], enter['argument']), ('wb-handoff', 'enter', 'QBK1 #todo'))
        self.assertEqual(self.route('#to')['handler'], 'hint')
        self.assertEqual(self.route('#unknown')['handler'], 'unknown')
        for text in ['讨论 #todo', '`#todo 内容` 的用法', '#todo 是什么意思', ' #todo 内容']:
            self.assertEqual(self.route(text)['handler'], 'none')
        self.assertEqual(self.index.read_text(), self.original)

    def test_invalid_registry_stops(self):
        doc = json.loads(self.original)
        for change in ['duplicate', 'skill', 'action', 'handler']:
            copy = json.loads(self.original)
            if change == 'duplicate':
                copy['commands'].append(copy['commands'][2])
            elif change == 'skill':
                copy['commands'][2]['skill'] = 'missing-skill'
            elif change == 'action':
                copy['commands'][2]['action'] = 'missing'
            else:
                copy['commands'][2]['handler'] = 'missing'
            self.index.write_text(json.dumps(copy))
            self.call('route', '#todo', ok=False)

    def test_draft_confirmation(self):
        self.assertEqual(self.route('#command 最近操作')['handler'], 'draft')
        self.assertEqual(self.index.read_text(), self.original)
        draft = {'entry': {'name': '#sample', 'usage': '#sample', 'description': '临时样例',
                           'example': '#sample', 'handler': 'skill', 'skill': 'tools-personal-todos',
                           'action': 'todo'}, 'purpose': '临时验收', 'parameters': '无',
                 'steps': ['查看'], 'output': '列表', 'permissions': '读取本地待办', 'examples': ['#sample']}
        raw = json.dumps(draft, ensure_ascii=False)
        fingerprint = self.call('digest', raw)
        self.call('register', raw, ok=False)
        changed = json.dumps({**draft, 'output': '已变更'}, ensure_ascii=False)
        self.call('register', changed, '--confirm-sha256', fingerprint, ok=False)
        self.assertEqual(self.index.read_text(), self.original)
        self.call('register', raw, '--confirm-sha256', fingerprint)
        self.assertEqual(self.route('#sample')['action'], 'todo')
        self.assertEqual((HERE / 'index.yaml').read_text(), self.original)


if __name__ == '__main__':
    unittest.main()
