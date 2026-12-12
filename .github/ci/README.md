# Continuous integration (CI)

This repository demonstrates a small, configuration-driven validation system for documentation and educational community resources. It does not build or deploy an application. These checks are specific to this repository; receiving repositories must adopt their own policy and workflows.

## Checks

| Workflow | Coverage | Trigger |
| --- | --- | --- |
| Repository standards | Required tracked files, JSON/YAML syntax, basic form structure, workflow safety rules, Python compilation, regression tests, actionlint | Push, PR, manual |
| Documentation command syntax | Bash on Linux, macOS and Windows Git Bash; PowerShell on Linux and Windows | Push, PR, manual |
| Internal links | Local paths and supported heading fragments in tracked Markdown, HTML and form text | Push, PR, manual, weekly |
| External links | HTTP(S) destinations and supported fragments | Manual, weekly |
| Markdown lint | Markdown structure and style | Push, PR, manual |
| Dependency review | Newly introduced dependencies | PR to main |
| OpenSSF Scorecard | Repository security practices | Main push, weekly |

## Components

| File | Responsibility |
| --- | --- |
| [core-policy.json](core-policy.json) | Required files for this repository, not a universal minimum |
| [check_repository.py](check_repository.py) | Configuration parsing, duplicate keys, basic form structure, read-only workflow permissions, pinned actions, checkout credentials and timeouts |
| [check_readme_commands.py](check_readme_commands.py) | Extract fenced shell examples with a Markdown parser; check syntax without running examples |
| [check_links.py](check_links.py) | Discover tracked documents, extract YAML strings into temporary Markdown, invoke Lychee and return its exit status |
| [lychee.toml](lychee.toml) | Shared link checking options and reviewed exceptions |
| [requirements.txt](requirements.txt) | Pinned Python parser dependencies |
| [test_ci.py](test_ci.py) | Regression tests with temporary Git repositories and controlled fixtures |

## Local validation

Run these commands from the repository root with Git and Python 3.12 installed. Use a virtual environment to isolate CI dependencies. Stage intended new files before validation because the scripts use Git's tracked-file list. Do not stage unrelated work merely to run checks.

```bash
python -m pip install -r .github/ci/requirements.txt
python .github/ci/check_repository.py
python -m compileall -q .github/ci
python -m unittest discover -s .github/ci -p 'test_*.py' -v
python .github/ci/check_readme_commands.py --shell bash
```

With PowerShell 7 (`pwsh`) installed, run the PowerShell parser from the repository root:

```powershell
python .github/ci/check_readme_commands.py --shell powershell
```

Install [Lychee v0.24.2](https://github.com/lycheeverse/lychee/releases/tag/lychee-v0.24.2) and [actionlint v1.7.12](https://github.com/rhysd/actionlint/releases/tag/v1.7.12) from their official distributions. Ensure they are on PATH. Run the internal link check offline and the external check when network access is available:

```bash
python .github/ci/check_links.py --mode internal --output .ci-reports/internal-links.md
python .github/ci/check_links.py --mode external --output .ci-reports/external-links.md
actionlint -color
```

Run the Markdown lint workflow locally with Node.js and a trusted installed version of markdownlint-cli2 if desired. The hosted workflows pin third-party Actions to verified full commit hashes. Review dependency changes before merging.

## Validation boundaries

- Bash labels `bash`, `sh` and `shell` are parsed with Bash; this does not establish strict POSIX compatibility. PowerShell labels `powershell`, `pwsh` and `ps1` are parsed with the PowerShell language parser. Use `text` for transcripts, output and intentionally incomplete snippets.
- Syntax validation never runs extracted commands; it cannot establish runtime behavior, permissions, installation success or compatibility with every shell version.
- Configuration and form checks are deliberately limited; actionlint checks workflow syntax separately. Test actual GitHub form rendering, inheritance, category slugs, routing and accessibility in a sandbox before deployment.
- Link checks use tracked Markdown/HTML and text in issue, discussion and vulnerability forms, not arbitrary source code. Temporary form inputs are created beside their source YAML and removed after the run; reports identify their source mapping in the job log. Canonical absolute policy links are preferable for inherited forms.
- External failures may indicate rate limits, authentication, bot protection, redirects or temporary outages. Verify them manually; do not accept unsuccessful HTTP statuses indiscriminately. Link checks cannot prove factual accuracy or accessibility.
- A skipped regression test is not a pass. Install the missing parser or Lychee and rerun when relevant. Hosted job status and actual repository settings remain separate evidence.

## References

- [GitHub Actions workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- [Secure use of GitHub Actions](https://docs.github.com/en/actions/reference/security/secure-use)
- [Lychee configuration](https://lychee.cli.rs/guides/config/)
- [actionlint](https://github.com/rhysd/actionlint)
