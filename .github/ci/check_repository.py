"""Validate the documented baseline and selected CI safety invariants."""

import argparse
import json
import re
import subprocess
import tomllib
from pathlib import Path

import yaml


class ConfigLoader(yaml.SafeLoader):
    """Use YAML 1.2-style booleans and reject duplicate mapping keys."""


ConfigLoader.yaml_implicit_resolvers = {
    key: [(tag, pattern) for tag, pattern in resolvers
          if tag != 'tag:yaml.org,2002:bool']
    for key, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}
ConfigLoader.add_implicit_resolver(
    'tag:yaml.org,2002:bool', re.compile(r'^(?:true|false)$', re.I),
    list('tTfF'),
)


def unique_mapping(loader, node):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node)
        if key in result:
            raise ValueError(f'duplicate YAML key: {key!r}')
        result[key] = loader.construct_object(value_node)
    return result


ConfigLoader.add_constructor('tag:yaml.org,2002:map', unique_mapping)


def unique_json(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'duplicate JSON key: {key}')
        result[key] = value
    return result


def load_config(path):
    source = path.read_text(encoding='utf-8')
    if path.suffix == '.json':
        return json.loads(source, object_pairs_hook=unique_json,
                          parse_constant=lambda value: reject_constant(value))
    if path.suffix == '.toml':
        return tomllib.loads(source)
    return yaml.load(source, Loader=ConfigLoader)


def reject_constant(value):
    raise ValueError(f'invalid JSON constant: {value}')


def tracked_files(root):
    raw = subprocess.check_output(['git', 'ls-files', '-z'], cwd=root)
    return sorted({Path(name) for name in raw.decode('utf-8').split('\0')
                   if name})


def require_read_permissions(value, location, errors):
    if value == 'read-all':
        return
    if not isinstance(value, dict) or any(
        scope not in ('read', 'none') for scope in value.values()
    ):
        errors.append(f'{location}: explicit read-only permissions required')


def inspect_workflow(doc, name):
    errors = []
    if not isinstance(doc, dict) or not isinstance(doc.get('jobs'), dict):
        return [f'{name}: expected a workflow with jobs']
    events = doc.get('on', {})
    if not events:
        errors.append(f'{name}: missing workflow trigger')
    if 'pull_request_target' in ([events] if isinstance(events, str) else events):
        errors.append(f'{name}: privileged pull_request_target is not allowed')
    require_read_permissions(doc.get('permissions'), name, errors)
    for job_id, job in doc['jobs'].items():
        where = f'{name}:{job_id}'
        if not isinstance(job, dict):
            errors.append(f'{where}: invalid job')
            continue
        if 'permissions' in job:
            require_read_permissions(job['permissions'], where, errors)
        if 'uses' not in job and not job.get('timeout-minutes'):
            errors.append(f'{where}: set a bounded job timeout')
        for step in [job, *job.get('steps', [])]:
            if not isinstance(step, dict) or 'uses' not in step:
                continue
            action = step['uses']
            if not isinstance(action, str) or not (
                action.startswith('./') or re.fullmatch(r'[^@\s]+@[0-9a-f]{40}', action)
            ):
                errors.append(f'{where}: unpinned action or reusable workflow: {action}')
            if isinstance(action, str) and action.startswith('actions/checkout@'):
                if step.get('with', {}).get('persist-credentials') is not False:
                    errors.append(f'{where}: checkout must not persist credentials')
    return errors


def inspect_form(doc, name):
    if not isinstance(doc, dict) or not isinstance(doc.get('body'), list) or not doc['body']:
        return [f'{name}: expected a nonempty form body']
    errors, ids = [], set()
    supported = {'markdown', 'input', 'textarea', 'dropdown', 'checkboxes'}
    for field in doc['body']:
        if not isinstance(field, dict) or field.get('type') not in supported:
            errors.append(f'{name}: unsupported field')
            continue
        attrs = field.get('attributes')
        if not isinstance(attrs, dict) or not attrs.get(
            'value' if field['type'] == 'markdown' else 'label'
        ):
            errors.append(f'{name}: missing field text or label')
        identifier = field.get('id')
        if identifier is not None:
            if not isinstance(identifier, str) or not re.fullmatch(r'[A-Za-z0-9_-]+', identifier):
                errors.append(f'{name}: invalid field ID')
            elif identifier in ids:
                errors.append(f'{name}: duplicate field ID {identifier}')
            else:
                ids.add(identifier)
    return errors


def validate(root, policy):
    errors = []
    files = tracked_files(root)
    for name in policy['required_files']:
        path = root / name
        if Path(name) not in files or not path.is_file() or path.stat().st_size == 0:
            errors.append(f'{name}: missing, untracked, or empty required file')
    for relative in files:
        path = root / relative
        name = relative.as_posix()
        if '__pycache__' in relative.parts or path.suffix == '.pyc':
            errors.append(f'{name}: generated bytecode must not be tracked')
        if name.startswith('.github/instructions/') and name.endswith('.instructions.md'):
            try:
                parts = path.read_text(encoding='utf-8').split('---', 2)
                if len(parts) != 3 or parts[0].strip():
                    raise ValueError('missing instruction front matter')
                metadata = yaml.load(parts[1], Loader=ConfigLoader)
                if not isinstance(metadata, dict) or not isinstance(metadata.get('applyTo'), str) or not metadata['applyTo'].strip():
                    raise ValueError('missing nonempty applyTo glob')
            except (OSError, ValueError, yaml.YAMLError) as exc:
                errors.append(f'{name}: {exc}')
        if path.suffix not in ('.yml', '.yaml', '.json', '.toml'):
            continue
        try:
            document = load_config(path)
            if document is None:
                raise ValueError('empty configuration')
            if name == '.github/ISSUE_TEMPLATE/config.yml':
                if not isinstance(document, dict) or not isinstance(document.get('blank_issues_enabled'), bool):
                    errors.append(f'{name}: explicit blank_issues_enabled boolean required')
            elif name.startswith('.github/workflows/'):
                errors.extend(inspect_workflow(document, name))
            elif (name.startswith(('.github/ISSUE_TEMPLATE/', '.github/DISCUSSION_TEMPLATE/'))
                  and relative.stem != 'config') or name.startswith('.github/VULNERABILITY_REPORT.'):
                errors.extend(inspect_form(document, name))
        except (OSError, ValueError, TypeError, AttributeError, yaml.YAMLError) as exc:
            errors.append(f'{name}: {exc}')
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path.cwd())
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        policy = load_config(root / '.github/ci/core-policy.json')
        errors = validate(root, policy)
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f'Configuration validation failed: {exc}\n')
    for error in errors:
        print(error)
    if not errors:
        print('Repository baseline and configuration checks passed.')
    return int(bool(errors))


if __name__ == '__main__':
    raise SystemExit(main())
