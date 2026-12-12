"""Check tracked documentation and text embedded in GitHub forms with Lychee."""

import argparse
import subprocess
import tempfile
import re
from contextlib import ExitStack
from pathlib import Path

from check_repository import load_config, tracked_files


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for child in value.values():
            yield from strings(child)
    elif isinstance(value, list):
        for child in value:
            yield from strings(child)


def is_form(path):
    name = path.as_posix()
    return path.suffix in ('.yml', '.yaml') and (
        name.startswith(('.github/ISSUE_TEMPLATE/', '.github/DISCUSSION_TEMPLATE/'))
        or name.startswith('.github/VULNERABILITY_REPORT.')
    )


def link_inputs(root, stack):
    inputs = []
    for relative in tracked_files(root):
        path = root / relative
        if relative.suffix.lower() in ('.md', '.html', '.htm'):
            inputs.append(path)
        elif is_form(relative):
            values = strings(load_config(path))
            text = '\n\n'.join(
                f'<{value}>' if re.fullmatch(r'https?://[^\s<>]+', value) else value
                for value in values
            )
            # Keep the original directory context for relative links. The
            # temporary file is never committed and is removed even on failure.
            with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', suffix='.md',
                                             prefix='link-form-', dir=path.parent,
                                             delete=False) as generated:
                temp = Path(generated.name)
                stack.callback(temp.unlink, missing_ok=True)
                generated.write(text)
            print(f'Form link source: {temp.name} -> {relative}', flush=True)
            inputs.append(temp)
    return inputs


def run(root, mode, output, executable='lychee'):
    root, output = root.resolve(), output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    with ExitStack() as stack:
        inputs = link_inputs(root, stack)
        if not inputs:
            raise ValueError('No tracked documentation or forms to check')
        command = [executable, '--config', str(root / '.github/ci/lychee.toml'),
                   '--format', 'markdown', '--output', str(output)]
        command += ['--offline'] if mode == 'internal' else ['--scheme', 'http', '--scheme', 'https']
        command += [str(path) for path in inputs]
        return subprocess.run(command, cwd=root, check=False).returncode


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path.cwd())
    parser.add_argument('--mode', choices=('internal', 'external'), required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    try:
        return run(args.root, args.mode, args.output)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f'Link check failed: {exc}\n')


if __name__ == '__main__':
    raise SystemExit(main())
