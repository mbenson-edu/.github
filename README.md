# Community health and repository standards

This repository defines the default community health files and recommended working practices for the personal GitHub account [`mbenson-edu`](https://github.com/mbenson-edu).

My focus is computing education: effective teaching, accessible learning, practical software engineering, responsible AI use, and student success. These materials show how I apply those principles to the design, development, and maintenance of professional and educational repositories.

## Community health

- [Accessibility statement](ACCESSIBILITY.md): accessibility goals, limitations, and barrier reporting.
- [Code of conduct](CODE_OF_CONDUCT.md): expectations for participation.
- [Contributing](CONTRIBUTING.md): how to propose and review changes.
- [Security](SECURITY.md): responsible vulnerability reporting.
- [Support](SUPPORT.md): where to obtain project or course assistance.

## Professional standards

| Standard | Focus |
| --- | --- |
| [Accessibility standard](docs/standards/accessibility.md) | Inclusive, usable learning materials |
| [Academic integrity](docs/standards/academic-integrity.md) | Honest work, attribution, and student privacy |
| [Responsible AI](docs/standards/responsible-ai.md) | Human oversight and learning-centered assistance |
| [Documentation](docs/standards/documentation.md) | Clear, accurate, maintainable communication |
| [Repository standards](docs/standards/repository-standards.md) | Consistent project organization and governance |
| [Software development](docs/standards/software-development.md) | Incremental development, testing, and security |
| [Licensing](docs/standards/licensing.md) | Ethical reuse and intellectual property |
| [Security](docs/standards/security.md) | Secure development, automation, and disclosure |
| [Privacy](docs/standards/privacy.md) | Data minimization and student information protection |

## Reusable resources

- [README template](docs/templates/README.md)
- [AI agent instructions template](docs/templates/AGENTS.md)
- [Security policy template](docs/templates/SECURITY.md)
- [Citation metadata template](docs/templates/CITATION.cff)
- [Agent instructions for this repository](AGENTS.md)
- [Copilot instructions for this repository](.github/copilot-instructions.md)
- [Educational community template adoption guide](docs/templates/github-community-templates.md): working examples for student and faculty participation.
- [Issue forms](.github/ISSUE_TEMPLATE)
- [Discussion category forms](.github/DISCUSSION_TEMPLATE)
- [General pull request template](.github/PULL_REQUEST_TEMPLATE.md)
- [Named pull request templates](.github/PULL_REQUEST_TEMPLATE)
- [Documentation and security workflows](.github/workflows)
- [Private vulnerability report form](.github/VULNERABILITY_REPORT.yml)
- [Dependabot configuration](.github/dependabot.yml)
- [Code ownership](.github/CODEOWNERS)
- [Changelog](.github/CHANGELOG.md) and [reusable changelog template](docs/templates/CHANGELOG.md)
- [Licensing decision questionnaire](docs/templates/licensing-decision-questionnaire.md)
- [CI architecture and local validation](.github/ci/README.md)
- [Path-specific Copilot instructions](.github/instructions)

## Scope and inheritance

GitHub can use supported community health files and issue, discussion category, and pull request templates from this public `.github` repository when an eligible repository has no overriding local configuration. See GitHub's [default community health files documentation](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file). The standards are my personal baseline, not institutional policy. Discussion forms require enabled Discussions and matching categories; named pull request templates require explicit selection. The adoption guide explains the differences and how to test them.

The default private vulnerability report form also applies to eligible repositories without their own form, but private reporting must be enabled in each affected repository. Workflows, Dependabot settings, CODEOWNERS, editor settings, licenses, and AI instructions are not automatically inherited. Copy or adapt them explicitly where appropriate. A repository's own requirements and license govern that repository. These standards do not supersede course instructions, employer policies, or applicable law.

## Quality assurance

The [CI guide](.github/ci/README.md) explains the repository's configuration-driven validation, regression tests, syntax-only documentation command checks, Markdown linting, and separate offline internal and scheduled external link checks. Link coverage includes tracked Markdown, HTML and text in GitHub YAML forms. The shell checks cover Bash and PowerShell without executing extracted examples. Workflows also validate selected safety rules and run actionlint.

From the repository root, with Git and Python 3.12 installed, run:

```bash
python -m pip install -r .github/ci/requirements.txt
python .github/ci/check_repository.py
python -m unittest discover -s .github/ci -p 'test_*.py' -v
```

See the CI guide for additional tools, commands, and validation boundaries. Passing checks supports review; it does not establish accessibility compliance, technical accuracy, instructional effectiveness or security. Verify hosted workflow results before making their statuses required.

## Security and privacy assurance

The security workflows review introduced dependencies on pull requests to `main` and evaluate repository practices with OpenSSF Scorecard on pushes to `main` and weekly. Scorecard results are retained as workflow artifacts for review rather than directly published to its API. Dependabot checks GitHub Actions and Python CI dependency versions weekly. Security checks are not proof of security or compliance. Enable and verify the applicable account and repository settings described in the [security standard](docs/standards/security.md), including private vulnerability reporting, dependency graph, alerts, secret scanning, push protection, and default-branch rules.

## License and attribution

Unless otherwise indicated, original materials in this repository are licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Noncommercial educational reuse is encouraged. Credit the original source, identify changes, and license shared adaptations under the same or a compatible license. See [LICENSE](LICENSE) and the [licensing standard](docs/standards/licensing.md).

This is a personal professional repository. References to institutions, products, or standards do not imply endorsement or institutional ownership.

## Citation

If you use, adapt, or reference these materials in educational resources, professional development, presentations, publications, or other projects, please cite this repository.

Use GitHub's **Cite this repository** feature or the citation metadata provided in [CITATION.cff](CITATION.cff).

Citation supports academic integrity, professional attribution, and recognition of intellectual contributions. Users must also comply with the attribution and other requirements of the applicable [license](LICENSE).
