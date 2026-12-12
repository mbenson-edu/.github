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

## Repository settings

- Choose public or private visibility deliberately; review the entire history before making a private repository public.
- Use multifactor authentication and least-privilege access. Enable private vulnerability reporting on public repositories where appropriate.
- Protect the default branch with applicable rulesets or branch protection; require passing checks once they are established. For solo projects, avoid review requirements that make maintenance impossible without another reviewer.
- Restrict workflow permissions, pin actions to verified full commit SHAs, and enable dependency and secret scanning features where supported.
- Enable Issues or Discussions only if they serve a clear purpose. Archive inactive repositories rather than implying ongoing maintenance.

## Account defaults

The public `.github` repository supplies supported default community health files. Repository-local equivalents take precedence. Licenses, AI instructions, editor settings, and workflows must be added or referenced separately in each repository. A standard in this repository is guidance, not an automatically enforced rule in another repository.

## References

- [GitHub default community health files](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file)
- [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use)
- [Documentation](documentation.md)
- [Software development](software-development.md)
