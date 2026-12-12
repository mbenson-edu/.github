# Agent instructions

## Purpose and scope

This repository contains personal community health files, professional standards, and reusable templates for a computing educator. It is primarily documentation, not a software application or an institutional course repository. These instructions apply to work in this repository; they are not account-wide GitHub settings. A nested `AGENTS.md` used as a template is not a policy for unrelated directories.

## Working principles

- Prioritize accuracy, integrity, accessibility, and learning value.
- Keep changes simple, focused, readable, and consistent with existing files.
- Distinguish requirements from recommendations and facts from assumptions.
- Consult official, current documentation for platform and standards claims.
- Never invent credentials, affiliations, outcomes, references, or policies.
- Protect student privacy, institutional intellectual property, and secrets.
- Do not change licensing, publish content, or modify repository settings without explicit authorization.

## Repository map and scoped guidance

| Location | Responsibility |
| --- | --- |
| Root Markdown policies | Community health, support and project orientation |
| `docs/standards/` | Personal professional practices |
| `docs/templates/` | Reusable, institution-independent examples |
| `.github/ISSUE_TEMPLATE/`, `.github/DISCUSSION_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE/` | Active community forms and named PR templates |
| `.github/ci/` | Policy, validators, dependencies and regression tests |
| `.github/workflows/` | Hosted validation and security workflows |
| `.github/instructions/` | Path-specific Copilot guidance |

Read applicable [scoped instructions](.github/instructions) and the [CI guide](.github/ci/README.md) explicitly when a client does not load them automatically. Do not assume a universal instruction precedence across agent clients. Preserve unrelated staged and unstaged work and distinguish this repository's requirements from reusable examples.

## Repository conventions

Use GitHub Flavored Markdown, descriptive headings, meaningful link text, UTF-8, LF line endings, and a final newline. Follow `.editorconfig` and `.markdownlint.yml`. Use clear issue forms and least-privilege workflows. Avoid duplicate guidance; link to canonical standards where appropriate. Use absolute canonical links in inherited community health documents. Use one physical line per prose paragraph or list item; let the renderer wrap text.

## Accessibility

Follow `ACCESSIBILITY.md` and `docs/standards/accessibility.md` for all relevant changes. Apply accessible Markdown, meaningful alternative text, readable instructional examples, and keyboard-friendly interfaces where applicable. Review AI-generated content for barriers, preserve existing accessibility features, and document unverified checks or limitations. Never claim WCAG conformance without supporting evidence.

## Security and privacy

Follow `SECURITY.md`, `docs/standards/security.md`, and `docs/standards/privacy.md`. Do not expose secrets or restricted data in prompts, files, logs, or examples; use synthetic data. Verify dependencies and their sources before adding them. Use read-only workflow permissions by default, SHA-pinned Actions, and safe handling of untrusted pull requests. Never introduce privileged workflows that execute untrusted code. Do not change security settings, rotate credentials, or rewrite history without explicit authorization. Report suspected exposures privately; do not reproduce them in public output.

## Education and AI

For teaching examples, identify the learner level and learning objective. Prefer simple examples, incremental explanations, and formative feedback. Do not generate active graded-assignment solutions for public release or infer institutional AI permissions. Ask for missing requirements when needed. The human maintainer is responsible for validating AI-assisted content.

## Validation and completion

Review the requested files and relevant standards before editing. Inspect repository status, identify impacted consumers, and make focused changes. Stage only intended new files if needed for tracked-file discovery; never stage unrelated changes. Run the following from the repository root with the prerequisites described in the CI guide:

```bash
python .github/ci/check_repository.py
python -m unittest discover -s .github/ci -p 'test_*.py' -v
python .github/ci/check_readme_commands.py --shell bash
```

Run the PowerShell parser, Markdown lint, internal or external link checks and actionlint as applicable. For automation changes, add regression tests that verify behavior, including failure cases. Update policy, documentation and workflows together. Review the final diff for unintended changes and sensitive content. Report what changed, who is affected, what checks actually ran, and any remaining limitations. Do not claim a check passed unless it was executed successfully.
