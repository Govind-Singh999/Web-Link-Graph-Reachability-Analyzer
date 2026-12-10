import unittest, subprocess, sys, json, tempfile
from pathlib import Path
from main import run

class Tests(unittest.TestCase):
    def test_valid_0(self):
        self.assertEqual(run({'pages': ['a', 'b', 'c', 'd'], 'links': [['a', 'b'], ['b', 'c'], ['c', 'a']], 'start': 'a'}), {'distances': {'a': 0, 'b': 1, 'c': 2}, 'unreachable': ['d']})
    def test_valid_1(self):
        self.assertEqual(run({'pages': ['a'], 'links': [['a', 'a']], 'start': 'a'}), {'distances': {'a': 0}, 'unreachable': []})
    def test_valid_2(self):
        self.assertEqual(run({'pages': ['a', 'b', 'c'], 'links': [['a', 'b'], ['b', 'c'], ['a', 'c']], 'start': 'a'}), {'distances': {'a': 0, 'b': 1, 'c': 1}, 'unreachable': []})
    def test_invalid_0(self):
        with self.assertRaises(ValueError): run({'pages': ['a', 'a'], 'links': [], 'start': 'a'})
    def test_invalid_1(self):
        with self.assertRaises(ValueError): run({'pages': ['a'], 'links': [['a', 'b']], 'start': 'a'})
    def test_invalid_2(self):
        with self.assertRaises(ValueError): run({'pages': ['a'], 'links': [], 'start': 'b'})
    def test_bad_schema(self):
        with self.assertRaises(ValueError): run({})
    def test_cli(self):
        p=subprocess.run([sys.executable,'-B','main.py','examples/input.json'],capture_output=True,text=True)
        self.assertEqual(p.returncode,0,p.stderr)
        self.assertEqual(json.loads(p.stdout),json.loads(Path('examples/output.json').read_text()))
    def test_cli_invalid(self):
        with tempfile.TemporaryDirectory() as t:
            path=Path(t)/'bad.json'; path.write_text('{bad')
            p=subprocess.run([sys.executable,'-B','main.py',str(path)],capture_output=True,text=True)
            self.assertEqual(p.returncode,2)
