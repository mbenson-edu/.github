"""Regression tests for local policy checks, shell parsing, and link inputs."""

import shutil
import subprocess
import tempfile
import unittest
from contextlib import ExitStack
from pathlib import Path
from unittest.mock import patch

from check_links import link_inputs, run
from check_readme_commands import examples, syntax_check
from check_repository import inspect_form, inspect_workflow, load_config, validate


class RepositoryFixture(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        subprocess.run(['git', 'init', '-q', str(self.root)], check=True)

    def add(self, path, content):
        file = self.root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(content, encoding='utf-8')
        subprocess.run(['git', 'add', '--', path], cwd=self.root, check=True)
        return file

    def test_missing_and_untracked(self):
        self.add('README.md', '# Demo\n')
        (self.root / 'LICENSE').write_text('license', encoding='utf-8')
        self.assertEqual(len(validate(self.root, {'required_files': ['README.md', 'LICENSE']})), 1)

    def test_duplicate_keys_and_yaml_on(self):
        path = self.add('test.yml', 'on: push\nflag: false\n')
        self.assertEqual(load_config(path), {'on': 'push', 'flag': False})
        path.write_text('on: push\non: pull_request\n', encoding='utf-8')
        with self.assertRaises(ValueError):
            load_config(path)
        path = self.add('test.json', '{"one": 1, "one": 2}')
        with self.assertRaises(ValueError):
            load_config(path)

    def test_generated_bytecode(self):
        self.add('cache/test.pyc', 'fixture')
        self.assertTrue(validate(self.root, {'required_files': []}))

    def test_yaml_links_and_cleanup(self):
        self.add('README.md', '# Demo\n')
        self.add('.github/ISSUE_TEMPLATE/example.yml', 'body:\n  - attributes:\n      value: "[Help](../../README.md)"\n')
        with ExitStack() as stack:
            paths = link_inputs(self.root, stack)
            generated = next(p for p in paths if p.name.startswith('link-form-'))
            self.assertIn('[Help](../../README.md)', generated.read_text())
            self.assertEqual(generated.parent, self.root / '.github/ISSUE_TEMPLATE')
        self.assertFalse(generated.exists())

    def test_link_failure_propagates_and_cleans(self):
        self.add('.github/ISSUE_TEMPLATE/example.yml', 'body: ["https://example.com"]\n')
        with patch('check_links.subprocess.run', return_value=subprocess.CompletedProcess([], 2)) as call:
            with patch('check_links.tracked_files', return_value=[Path('.github/ISSUE_TEMPLATE/example.yml')]):
                self.assertEqual(run(self.root, 'external', self.root / 'report.md'), 2)
            self.assertIn('--scheme', call.call_args.args[0])
        self.assertFalse(list(self.root.rglob('link-form-*.md')))

    @unittest.skipUnless(shutil.which('lychee'), 'Lychee not installed')
    def test_real_internal_links(self):
        self.add('.github/ci/lychee.toml', 'include_fragments = "anchor-only"\n')
        self.add('target.md', '# Heading\n')
        self.add('README.md', '# Demo\n\n[Link](target.md#heading)\n')
        self.assertEqual(run(self.root, 'internal', self.root / 'report.md'), 0)
        self.add('.github/ISSUE_TEMPLATE/example.yml', 'body: ["[Link](../../target.md#heading)"]\n')
        self.assertEqual(run(self.root, 'internal', self.root / 'report.md'), 0)
        self.add('.github/ISSUE_TEMPLATE/example.yml', 'body: ["[Link](../../target.md#missing-heading)"]\n')
        self.assertNotEqual(run(self.root, 'internal', self.root / 'report.md'), 0)
        self.add('.github/ISSUE_TEMPLATE/example.yml', 'body: ["[Link](../../target.md#heading)"]\n')
        self.add('README.md', '# Demo\n\n[Link](missing.md)\n')
        self.assertNotEqual(run(self.root, 'internal', self.root / 'report.md'), 0)


class PolicyTests(unittest.TestCase):
    def test_workflow_safety(self):
        job = {'timeout-minutes': 5, 'steps': [{'uses': 'actions/checkout@' + 'a' * 40,
                                               'with': {'persist-credentials': False}}]}
        workflow = {'on': 'push', 'permissions': {'contents': 'read'}, 'jobs': {'test': job}}
        self.assertEqual(inspect_workflow(workflow, 'ci'), [])
        workflow['on'] = 'pull_request_target'
        workflow['permissions'] = 'write-all'
        job['steps'][0]['uses'] = 'actions/checkout@v7'
        job['steps'][0]['with']['persist-credentials'] = True
        self.assertEqual(len(inspect_workflow(workflow, 'ci')), 4)

    def test_duplicate_form_id(self):
        field = {'type': 'input', 'id': 'field', 'attributes': {'label': 'Field'}}
        self.assertEqual(len(inspect_form({'body': [field, field]}, 'form')), 1)


class CommandTests(unittest.TestCase):
    def test_supported_fences_only(self):
        source = '~~~bash\necho hi\n~~~\n```text\n$ example\n```\n```ps1\n$x = 1\n```\n'
        self.assertEqual(list(examples(source)), [(1, 'bash', 'echo hi\n'), (7, 'powershell', '$x = 1\n')])

    @unittest.skipUnless(shutil.which('bash'), 'Bash not installed')
    def test_bash_does_not_execute(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / 'never-created'
            self.assertIsNone(syntax_check('bash', f'touch "{target}"\n'))
            self.assertFalse(target.exists())
        self.assertIsNotNone(syntax_check('bash', 'if true; then\n'))

    @unittest.skipUnless(shutil.which('pwsh'), 'PowerShell not installed')
    def test_powershell_does_not_execute(self):
        with tempfile.TemporaryDirectory() as temp:
            target = str(Path(temp) / 'never-created').replace("'", "''")
            self.assertIsNone(syntax_check('powershell', f"New-Item -Path '{target}'"))
            self.assertFalse(Path(temp, 'never-created').exists())
        self.assertIsNotNone(syntax_check('powershell', 'if ('))


if __name__ == '__main__':
    unittest.main()
