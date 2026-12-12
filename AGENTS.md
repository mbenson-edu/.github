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

## Repository conventions

Use GitHub Flavored Markdown, descriptive headings, meaningful link text, UTF-8, LF line endings, and a final newline. Follow `.editorconfig` and `.markdownlint.yml`. Use clear issue forms and least-privilege workflows. Avoid duplicate guidance; link to canonical standards where appropriate. Use absolute canonical links in inherited community health documents. Use one physical line per prose paragraph or list item; let the renderer wrap text.

## Accessibility

Follow `ACCESSIBILITY.md` and `docs/standards/accessibility.md` for all relevant changes. Apply accessible Markdown, meaningful alternative text, readable instructional examples, and keyboard-friendly interfaces where applicable. Review AI-generated content for barriers, preserve existing accessibility features, and document unverified checks or limitations. Never claim WCAG conformance without supporting evidence.

## Security and privacy

Follow `SECURITY.md`, `docs/standards/security.md`, and `docs/standards/privacy.md`. Do not expose secrets or restricted data in prompts, files, logs, or examples; use synthetic data. Verify dependencies and their sources before adding them. Use read-only workflow permissions by default, SHA-pinned Actions, and safe handling of untrusted pull requests. Never introduce privileged workflows that execute untrusted code. Do not change security settings, rotate credentials, or rewrite history without explicit authorization. Report suspected exposures privately; do not reproduce them in public output.

## Education and AI

For teaching examples, identify the learner level and learning objective. Prefer simple examples, incremental explanations, and formative feedback. Do not generate active graded-assignment solutions for public release or infer institutional AI permissions. Ask for missing requirements when needed. The human maintainer is responsible for validating AI-assisted content.

## Validation and completion

Review the requested files and relevant standards before editing. After edits, check the diff, run available Markdown lint and local link checks, validate YAML syntax and review security-sensitive configuration when applicable, and identify unverified external links or checks that could not run. Report changed files, tests, and limitations. Do not claim a check passed unless it was executed successfully.
