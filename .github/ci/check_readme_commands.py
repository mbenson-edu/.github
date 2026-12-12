"""Parse fenced shell examples without running the documented commands."""

import argparse
import os
import subprocess
from pathlib import Path

from markdown_it import MarkdownIt

from check_repository import tracked_files

LANGUAGES = {'bash': 'bash', 'sh': 'bash', 'shell': 'bash',
             'powershell': 'powershell', 'pwsh': 'powershell', 'ps1': 'powershell'}
PS_PARSE = """
$source = [Console]::In.ReadToEnd()
$tokens = $null
$errors = $null
[void][System.Management.Automation.Language.Parser]::ParseInput($source, [ref]$tokens, [ref]$errors)
if ($errors.Count -gt 0) {
    $errors | ForEach-Object { [Console]::Error.WriteLine($_.Message) }
    exit 1
}
exit 0
"""


def examples(source):
    for token in MarkdownIt('commonmark').parse(source):
        if token.type != 'fence' or not token.info.strip():
            continue
        label = token.info.strip().split()[0].lower()
        if label in LANGUAGES:
            yield token.map[0] + 1, LANGUAGES[label], token.content


def syntax_check(shell, source, executable=None):
    env = os.environ.copy()
    for key in ('BASH_ENV', 'ENV', 'SHELLOPTS', 'BASHOPTS'):
        env.pop(key, None)
    if shell == 'bash':
        command = [executable or 'bash', '--noprofile', '--norc', '-n']
    else:
        command = [executable or 'pwsh', '-NoProfile', '-NonInteractive',
                   '-Command', PS_PARSE]
    result = subprocess.run(command, input=source, encoding='utf-8',
                            capture_output=True, env=env, timeout=15, check=False)
    return None if result.returncode == 0 else (result.stderr.strip() or 'parser failed')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path.cwd())
    parser.add_argument('--shell', choices=('bash', 'powershell'), required=True)
    parser.add_argument('--executable')
    args = parser.parse_args()
    failures, count = 0, 0
    for file in tracked_files(args.root):
        if file.suffix.lower() != '.md':
            continue
        for line, shell, source in examples((args.root / file).read_text(encoding='utf-8')):
            if shell != args.shell:
                continue
            count += 1
            try:
                error = syntax_check(shell, source, args.executable)
            except (OSError, subprocess.TimeoutExpired) as exc:
                parser.exit(1, f'Cannot run {shell} parser: {exc}\n')
            if error:
                failures += 1
                print(f'{file}:{line}: {error}')
    print(f'{args.shell}: checked {count} examples; {failures} failed.')
    return int(bool(failures))


if __name__ == '__main__':
    raise SystemExit(main())
