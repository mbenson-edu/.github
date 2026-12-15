# Changelog

Notable changes to this repository are recorded here using the categories described by [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Changes remain unreleased until an actual versioned release is created. See the [reusable changelog template](../docs/templates/CHANGELOG.md) for a starting point for other repositories.

## Unreleased

### Added

- **Community standards:** Established contribution, support, conduct, security, accessibility and professional standards for personal educational repositories. **Impact:** Contributors have a consistent reference. **Action required:** Review the applicable standards before contributing. ([5840e71](https://github.com/mbenson-edu/.github/commit/5840e71))
- **Accessibility:** Added a public accessibility statement and reporting form. **Impact:** Users can report barriers using a structured form. **Action required:** Use private channels for sensitive matters. ([408627b](https://github.com/mbenson-edu/.github/commit/408627b))
- **Educational community templates:** Added learner and educator issue, discussion and PR templates and an adoption guide. **Impact:** Maintainers can adapt them to their own educational context. **Action required:** Configure and test destination settings before adoption. ([5423d2b](https://github.com/mbenson-edu/.github/commit/5423d2b))
- **Quality assurance:** Added repository policy checks, syntax-only Bash and PowerShell validation, centralized link checks and CI regression tests. **Impact:** Documentation and automation changes receive additional validation. **Action required:** Install the CI dependencies for local checks and verify hosted workflows before requiring their statuses.
- **AI and adoption guidance:** Added path-specific Copilot instructions, template directory guides and a licensing questionnaire. **Impact:** Educators and agents have more targeted guidance. **Action required:** Adapt the examples to local needs and verify reuse rights.

### Changed

- **Code ownership:** Clarified repository-specific ownership and independent review limitations. **Impact:** Solo maintenance does not imply independent approval. **Action required:** None. ([427e19a](https://github.com/mbenson-edu/.github/commit/427e19a))
- **Link checks:** Split internal and external link validation into dedicated workflows. **Impact:** Separate schedules, reports and status checks replace the combined workflow. **Action required:** None for this repository; use the dedicated workflow names when configuring required checks.
- **Changelog:** Replaced sample entries in the live changelog with actual history and the current unreleased changes. **Impact:** Readers can distinguish changes from template examples. **Action required:** Record future notable changes here.

### Removed

- **Legacy link check:** Removed the redundant combined `link-check.yml` workflow in favor of the dedicated internal and external link workflows. **Impact:** Eliminates duplicate validation and obsolete Lychee settings. **Action required:** Update any external references to the retired workflow.

### Security

- **Security and privacy:** Added private reporting guidance, dependency review, Dependabot, Scorecard and secure contribution standards. **Impact:** More explicit controls and reporting routes. **Action required:** Enable and verify applicable GitHub settings. ([fa801dd](https://github.com/mbenson-edu/.github/commit/fa801dd))
- **CI dependencies:** Extended Dependabot to the Python parser dependencies and pinned the new workflow actions. **Impact:** Dependency updates can be reviewed alongside automation changes. **Action required:** Review and test dependency changes before merging.
