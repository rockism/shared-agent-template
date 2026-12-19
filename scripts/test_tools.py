#!/usr/bin/env python3
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import timedelta
from pathlib import Path
from unittest.mock import patch

from acceptance_demo import DAY, RECIPIENT, TASK, Inbox, MissingPartInbox, run
from validate import validate

ROOT = Path(__file__).resolve().parents[1]


class ToolsTest(unittest.TestCase):
    def test_init_and_refuse_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / 'workspace with spaces'
            cmd = [sys.executable, str(ROOT / 'scripts/init_workspace.py'), str(dest)]
            first = subprocess.run(cmd, cwd=tmp, capture_output=True)
            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertFalse(validate(dest, 'workspace'))
            guide = (dest / 'AGENTS.md').read_text(encoding='utf-8')
            self.assertIn('scheduled-task-acceptance.md', guide)
            self.assertTrue((dest / 'scheduled-task-acceptance.md').is_file())
            original = (dest / 'policy.md').read_bytes()
            self.assertNotEqual(subprocess.run(cmd, cwd=tmp, capture_output=True).returncode, 0)
            self.assertEqual(original, (dest / 'policy.md').read_bytes())
            (dest / 'policy.md').unlink()
            self.assertTrue(validate(dest, 'workspace'))

    def test_workspace_requires_acceptance_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / 'workspace'
            shutil.copytree(ROOT / 'examples/workspace', dest)
            for name in ('AGENTS.md', 'scheduled-task-acceptance.md'):
                with self.subTest(name=name):
                    file = dest / name
                    file.unlink()
                    self.assertIn('missing: ' + name, validate(dest, 'workspace'))
                    shutil.copyfile(ROOT / 'examples/workspace' / name, file)

    def test_refuse_inside_template(self):
        cmd = [sys.executable, str(ROOT / 'scripts/init_workspace.py'), str(ROOT / 'local/test')]
        self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
        self.assertFalse((ROOT / 'local/test').exists())

    def test_tampering_links_and_unlisted_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            clone = Path(tmp) / 'template'
            shutil.copytree(ROOT, clone, ignore=shutil.ignore_patterns('__pycache__'))
            self.assertFalse(validate(clone, 'template'))
            with (clone / 'README.md').open('a') as f:
                f.write('\n[broken](missing.md)\n')
            (clone / 'unexpected.txt').write_text('unlisted')
            errors = validate(clone, 'template')
            self.assertTrue(any('hash' in e for e in errors))
            self.assertTrue(any('relative link' in e for e in errors))
            self.assertTrue(any('membership' in e for e in errors))


class AcceptanceTest(unittest.TestCase):
    def test_complete_delivery_silent(self):
        inbox = Inbox()
        self.assertTrue(run(inbox, DAY, (2, 3)))
        self.assertEqual(inbox.alerts, [])
        self.assertEqual(list(inbox.messages.values()), [
            (RECIPIENT, f'1/2 {TASK} · {DAY}'),
            (RECIPIENT, '2/2 甲組 2 篇，乙組 3 篇，共 5 篇')])

    def test_invalid_source_never_sent(self):
        for day, counts, step in [(DAY - timedelta(days=7), (1, 2), '資料日期'),
                                  (DAY, (2,), '來源欄位'), (DAY, (1, -1), '來源欄位')]:
            with self.subTest(day=day, counts=counts):
                inbox = Inbox()
                self.assertFalse(run(inbox, day, counts))
                self.assertEqual(inbox.messages, {})
                self.assertEqual(len(inbox.alerts), 1)
                self.assertTrue(inbox.alerts[0].startswith(f'{TASK}｜{step}｜'))

    def test_missing_part_alerts_once_without_resend(self):
        inbox = MissingPartInbox()
        self.assertFalse(run(inbox, DAY, (2, 3)))
        self.assertEqual(len(inbox.messages), 2)
        self.assertEqual(inbox.alerts, [f'{TASK}｜讀回｜找不到第 2 段（demo-2）'])

    def test_receipt_does_not_prove_delivery(self):
        for method, result, step in [('send', 'duplicate', '發送收據'),
                                     ('send', '', '發送收據'),
                                     ('read', ('別的收件箱', 'x'), '收件對象'),
                                     ('read', (RECIPIENT, 'truncated'), '內容比對')]:
            with self.subTest(step=step):
                inbox = Inbox()
                with patch.object(inbox, method, return_value=result):
                    self.assertFalse(run(inbox, DAY, (2, 3)))
                self.assertEqual(len(inbox.alerts), 1)
                self.assertTrue(inbox.alerts[0].startswith(f'{TASK}｜{step}｜'))


if __name__ == '__main__':
    unittest.main()
