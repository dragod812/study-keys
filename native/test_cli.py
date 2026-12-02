"""Exercise the installed zipapp, shipped manual and real MCP transport in isolation."""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from install_cli import build_cli
from mcp_server import TOOLS


class CLITests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.bin = build_cli(self.root / 'bin/study-keys')
        self.env = {**os.environ, 'HOME': str(self.root / 'empty-home')}

    def run_cli(self, *arguments, input=None, check=False):
        return subprocess.run([str(self.bin), *arguments], input=input, text=True, capture_output=True, env=self.env, cwd=self.root, check=check, timeout=15)

    def fake(self, replies):
        path = self.root / 'fake-mcp'
        path.write_text('#!' + sys.executable + '\nimport sys\nsys.stdin.read()\n' + ''.join('print(' + repr(json.dumps(reply)) + ')\n' for reply in replies))
        path.chmod(0o700); return path

    def result(self, data):
        return [{'jsonrpc': '2.0', 'id': 1, 'result': {}}, {'jsonrpc': '2.0', 'id': 2, 'result': data}]

    def test_skill_and_schemas_work_outside_checkout_without_home_or_browser(self):
        skill = self.run_cli('--skill', check=True).stdout
        self.assertRegex(skill, r'\A---\nname: study-keys\ndescription: [^\n]+\n---\n')
        self.assertEqual(skill, (Path(__file__).resolve().parent.parent / 'skills/study-keys/SKILL.md').read_text())
        self.assertFalse((self.root / 'empty-home').exists())
        self.assertIn('--file FILE', self.run_cli('call', '--help', check=True).stdout)
        self.assertEqual(json.loads(self.run_cli('tools', check=True).stdout)['data']['tools'], TOOLS)
        for tool in TOOLS:
            self.assertEqual(json.loads(self.run_cli('schema', tool['name'], check=True).stdout)['data'], tool)

    def test_bad_arguments_fail_before_companion_or_store_access(self):
        for args in [('bad-command',), ('call', 'shell', '--json', '{}'), ('call', 'add_note', '--json', '[]'), ('call', 'status', '--json', '{"x":1}'), ('call', 'status', '--json', '{"browserId":"x","browserId":"y"}'), ('call', 'status', '--json', '{"browserId":NaN}'), ('read',), ('call', 'status', '--json', ' '*650001)]:
            # The huge inline argument may exceed the OS argv limit; stdin is tested separately.
            if len(args[-1]) > 650000: continue
            p = self.run_cli(*args); self.assertEqual(p.returncode, 2, p.stderr); self.assertFalse(json.loads(p.stdout)['ok']); self.assertNotIn('Traceback', p.stderr)
        p = self.run_cli('call', 'status', '--file', '-', input=' '*650001)
        self.assertEqual(p.returncode, 2)
        self.assertFalse((self.root / 'empty-home').exists())

    def test_missing_companion_and_offline_status_have_actionable_errors(self):
        p = self.run_cli('status'); self.assertEqual(p.returncode, 3); self.assertEqual(json.loads(p.stdout)['error']['code'], 'companion_missing')
        launcher = self.fake(self.result({'structuredContent': {'browsers': []}}))
        p = self.run_cli('--launcher', str(launcher), 'status'); self.assertEqual(p.returncode, 3); self.assertIn('AI agents', json.loads(p.stdout)['error']['hint'])

    def test_malformed_replies_always_emit_structured_uncertain_errors(self):
        for replies in [[[]], self.result([]), self.result({'structuredContent': []}), self.result({'structuredContent': {'browsers': 'bad'}}), self.result({'structuredContent': {'browsers': [None]}}), self.result({'content': 'bad'}), self.result({'isError': True, 'content': [None]})]:
            launcher = self.fake(replies)
            p = self.run_cli('--launcher', str(launcher), 'status')
            self.assertEqual(p.returncode, 5, (replies, p.stderr)); self.assertEqual(json.loads(p.stdout)['error']['code'], 'invalid_response'); self.assertFalse(p.stderr)

    def test_conflicts_and_unknown_outcomes_have_distinct_exit_codes(self):
        for message, code in [('Stale page revision', 4), ('Annotations changed. Read the page again before applying changes.', 4), ('Notebook changed. Read the notebook again before applying changes.', 4), ('Browser disconnected. A write may have completed.', 5), ('Passage missing', 1)]:
            launcher = self.fake(self.result({'isError': True, 'content': [{'type': 'text', 'text': message}]}))
            p = self.run_cli('--launcher', str(launcher), 'call', 'add_note', '--json', '{"url":"https://example.com","requestId":"test","pageRevision":"rev","note":"test"}')
            self.assertEqual(p.returncode, code); self.assertFalse(json.loads(p.stdout)['ok'])

    def test_large_reply_before_input_cannot_deadlock_transport(self):
        launcher = self.root / 'large-mcp'
        initialized = {'jsonrpc': '2.0', 'id': 1, 'result': {'instructions': 'x' * 200000}}
        reply = {'jsonrpc': '2.0', 'id': 2, 'result': {'structuredContent': {'saved': True}}}
        launcher.write_text('#!' + sys.executable + '\nimport sys\nprint(' + repr(json.dumps(initialized)) + ',flush=True)\nsys.stdin.read()\nprint(' + repr(json.dumps(reply)) + ',flush=True)\n')
        launcher.chmod(0o700)
        (self.root / 'large.json').write_text(json.dumps({'url': 'https://example.com', 'requestId': 'large-test', 'pageRevision': 'revision', 'note': 'x' * 400000}))
        p = self.run_cli('--launcher', str(launcher), 'call', 'add_note', '--file', 'large.json')
        self.assertEqual(p.returncode, 0, p.stdout); self.assertTrue(json.loads(p.stdout)['data']['saved'])

    def test_browser_selection_and_image_output_never_overwrite(self):
        launcher = self.fake(self.result({'structuredContent': {'browsers': [{'browserId': 'bridge-123'}]}}))
        p = self.run_cli('--launcher', str(launcher), 'status', '--browser', 'bridge-123'); self.assertTrue(json.loads(p.stdout)['data']['connected'])
        self.assertEqual(self.run_cli('--launcher', str(launcher), 'status', '--browser', 'bridge-other').returncode, 3)
        launcher = self.fake(self.result({'content': [{'type': 'image', 'mimeType': 'image/png', 'data': 'iVBORw0KGgo='}]}))
        p = self.run_cli('--launcher', str(launcher), 'call', 'render_notebook', '--json', '{"url":"https://example.com"}', '--image', 'notebook.png'); self.assertEqual(p.returncode, 0, p.stdout)
        self.assertEqual((self.root / 'notebook.png').read_bytes(), b'\x89PNG\r\n\x1a\n')
        p = self.run_cli('--launcher', str(launcher), 'call', 'render_notebook', '--json', '{"url":"https://example.com"}', '--image', 'notebook.png'); self.assertEqual(p.returncode, 2)

    def test_full_companion_install_adds_cli_and_preserves_existing_notes(self):
        native = Path(__file__).resolve().parent
        home = Path(self.env['HOME']); keep = home / '.study-keys/pages/keep.txt'
        keep.parent.mkdir(parents=True); keep.write_text('existing reading data')
        subprocess.run([sys.executable, str(native / 'install.py'), '--extension-id', 'jcjililghkknjbifgcnnkipiblmmmhid'], env=self.env, capture_output=True, text=True, check=True, timeout=15)
        installed = home / '.local/bin/study-keys'
        self.assertTrue(os.access(installed, os.X_OK)); self.assertEqual(keep.read_text(), 'existing reading data')
        skill = subprocess.check_output([str(installed), '--skill'], env=self.env, cwd=self.root, text=True)
        self.assertEqual(skill, self.run_cli('--skill', check=True).stdout)
        p = subprocess.run([str(installed), 'status'], env=self.env, capture_output=True, text=True, timeout=15)
        self.assertEqual(p.returncode, 3); self.assertEqual(json.loads(p.stdout)['error']['code'], 'browser_disconnected')
        target = self.root / 'preserved'; target.write_text('keep')
        link = self.root / 'cli-link'; link.symlink_to(target)
        with self.assertRaises(ValueError): build_cli(link)
        self.assertEqual(target.read_text(), 'keep')

    def test_real_mcp_launcher_and_shipped_example_arguments(self):
        # Real server/validation/stdio transport, no fake server replies; dispatch is
        # deliberately fixture-only because unit tests must not touch user tabs.
        native = Path(__file__).resolve().parent
        launcher = self.root / 'launch-mcp'
        script = self.root / 'fixture-server.py'
        script.write_text('import sys\nsys.path.insert(0,' + repr(str(native)) + ')\nimport mcp_server\ndef dispatch(store,command,browser=None):\n    return {"echo":command,"browser":browser}\nmcp_server.dispatch=dispatch\nmcp_server.run(' + repr(str(self.root / 'library')) + ')\n')
        launcher.write_text('#!/bin/sh\nexec ' + shutil.which('python3') + ' ' + str(script) + '\n'); launcher.chmod(0o700)
        p = self.run_cli('--launcher', str(launcher), 'read', 'https://example.com/article', '--browser', 'bridge-test')
        data = json.loads(p.stdout)['data']; self.assertEqual(data['echo']['arguments'], {'url': 'https://example.com/article', 'open': False}); self.assertEqual(data['browser'], 'bridge-test')
        skill = self.run_cli('--skill', check=True).stdout
        example = re.search(r"python3 - <<'PY' > change.json\n(.*?)\nPY", skill, re.S).group(1)
        (self.root / 'page.json').write_text(json.dumps({'ok': True, 'data': {'page': {'url': 'https://example.com/article'}, 'pageRevision': 'revision', 'source': {'text': 'Study Keys uses the existing notebook.', 'contentHash': 'hash'}}}))
        generated = subprocess.run([sys.executable, '-c', example], cwd=self.root, capture_output=True, text=True, check=True).stdout
        (self.root / 'change.json').write_text(generated)
        p = self.run_cli('--launcher', str(launcher), 'call', 'create_highlight', '--file', 'change.json', check=True)
        self.assertEqual(json.loads(p.stdout)['data']['echo']['arguments']['quote'], 'Study Keys uses the existing notebook.')


if __name__ == '__main__': unittest.main()
