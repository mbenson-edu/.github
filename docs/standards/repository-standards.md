# Repository standards

A professional repository makes its purpose, ownership, usage, and maintenance status clear. Apply these practices proportionately: a small documentation repository does not need the infrastructure of a production application.

## Baseline for public repositories

| Item | Practice |
| --- | --- |
| Name and description | Use a concise, descriptive name and explain the purpose. |
| README | Identify audience, usage, status, support, and license. |
| License | Include the appropriate license text and scope locally. |
| Community health | Use account defaults or repository-specific alternatives. |
| History | Use meaningful commits and preserve useful change history. |
| Privacy | Publish only material cleared for public distribution. |
| Quality | Run checks proportionate to project risk and complexity. |

Add `src/`, `tests/`, `docs/`, `examples/`, or `assets/` when the content justifies them. Use descriptive lowercase folder names and conventional GitHub filenames. Avoid empty directory trees and unnecessary boilerplate. Use `CITATION.cff` for substantive reusable educational or software projects when a formal citation is useful; verify author, title, and version metadata.

## Practice classification

| Level | Meaning | Examples |
| --- | --- | --- |
| Required baseline | Necessary for responsible public publication under these personal standards | Clear purpose, explicit rights and licensing, privacy and secrets protection, applicable community health guidance |
| Recommended | Generally beneficial; adapt to the repository's scope | Automated Markdown and link checks, meaningful changelog, structured contribution templates, dependency updates when dependencies exist |
| Conditional | Adopt when justified by risk, collaboration or content | CODEOWNERS, mandatory independent reviews, CodeQL, Scorecard, schema validation, command syntax checks and cross-platform matrices |

These classifications guide professional judgment rather than establish a universal checklist. The [CI policy](../../.github/ci/core-policy.json) specifies required files for this repository alone; adjust it deliberately when adopting the approach elsewhere.

## Repository settings

- Choose public or private visibility deliberately; review the entire history before making a private repository public.
- Use multifactor authentication and least-privilege access. Enable private vulnerability reporting on public repositories where appropriate.
- Protect the default branch with applicable rulesets or branch protection; require passing checks once they are established. For solo projects, avoid review requirements that make maintenance impossible without another reviewer.
- Restrict workflow permissions, pin actions to verified full commit SHAs, and enable dependency and secret scanning features where supported.
- Enable the dependency graph, Dependabot alerts and security updates, secret scanning, and push protection where available. Configure private reporting and verify notification settings. Use appropriate dependency review and static analysis for the project.
- Use CODEOWNERS to identify actual review responsibilities where useful. In a solo repository, ownership does not constitute independent review.
- Enable Issues or Discussions only if they serve a clear purpose. Archive inactive repositories rather than implying ongoing maintenance.

## Account defaults

The public `.github` repository supplies supported default community health files. Repository-local equivalents take precedence. A valid local issue template or issue chooser configuration replaces the entire default issue template set. Discussion forms require matching categories and named pull request templates require explicit selection. See the [educational community template adoption guide](../templates/github-community-templates.md) for practical examples and setup guidance. The default private vulnerability reporting form can also be inherited where private reporting is enabled. Licenses, AI instructions, editor settings, workflows, CODEOWNERS, Dependabot configurations, and repository rules must be added or configured separately in each repository. A standard in this repository is guidance, not an automatically enforced rule in another repository.

## References

- [GitHub default community health files](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file)
- [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use)
- [Documentation](documentation.md)
- [Software development](software-development.md)
- [Security standard](security.md)
- [Privacy standard](privacy.md)
