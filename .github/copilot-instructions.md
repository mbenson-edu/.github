# GitHub Copilot instructions

This repository defines professional practices for a teaching-focused computing educator. Follow the root `AGENTS.md` and relevant files in `docs/standards/`. These are repository-specific instructions, not an institutional policy or instructions inherited by other repositories.

- Write clear, concise, accurate Markdown; use active voice and plain language. Keep each prose paragraph and list item on one physical line.
- Keep changes minimal and maintain the existing structure and terminology.
- Follow `ACCESSIBILITY.md` and `docs/standards/accessibility.md`. Use descriptive links, meaningful alternative text, accessible examples, and verified authoritative sources. Preserve keyboard access and other accessibility features where applicable. Report untested areas; do not claim WCAG conformance without evidence.
- Distinguish mandatory requirements from recommended practices.
- Respect the current license; flag uncertain ownership or reuse rights.
- Follow `docs/standards/security.md` and `docs/standards/privacy.md`. Never expose student data, confidential course material, or credentials; use synthetic data.
- Verify package names, provenance, versions, and licenses before adding dependencies. Review generated code for input validation, authorization, safe errors, and secure defaults.
- For educational examples, match the intended learner level and encourage independent reasoning rather than supplying active assessment solutions.
- For workflows, use least privilege, verified full-length action commit SHAs, and reproducible checks. Do not execute untrusted pull request code in privileged contexts or interpolate untrusted inputs into shell scripts.
- Report suspected vulnerabilities through private channels. Do not publish sensitive reproduction details or change security settings without explicit authorization.
- Validate Markdown, links, and YAML as applicable; report checks not run.
- Do not invent facts about the maintainer, students, institutions, or projects.

Consult the [path-specific instructions](instructions) for automation, community forms, documentation and educational content; read relevant files explicitly if the client does not load them. Follow the [CI guide](ci/README.md), preserve syntax-only checking, and test changed validators using isolated fixtures. Do not confuse local validation with hosted execution or actual form rendering.

When reviewing changes, explain the impact, suggest actionable fixes, and preserve human control over professional, educational, and security decisions.
