# Security standard

Security is a shared responsibility throughout the software development lifecycle (SDLC). These personal practices draw on established industry guidance and are scaled to a project's risk, complexity, and learning objectives. They do not assert certification or formal compliance.

## Core principles

- Design for security early; identify assets, trust boundaries, threats, and reasonable mitigations before implementation.
- Use secure defaults, least privilege, and complementary controls. Minimize exposed services, data, dependencies, and permissions.
- Prefer well-maintained platform security features and established libraries over custom cryptography or authentication.
- Make failure safe: validate untrusted input, handle errors without revealing secrets, and authorize operations on the server where applicable.
- Treat AI-generated code, configuration, dependencies, and commands as untrusted until verified by a human.

## Security throughout the SDLC

| Phase | Practices |
| --- | --- |
| Requirements | Identify sensitive data, misuse cases, and security acceptance criteria. |
| Design | Consider threat modeling, trust boundaries, access controls, and secure defaults. |
| Implementation | Validate input, protect secrets, use safe APIs, and verify dependencies. |
| Verification | Test negative cases and authorization boundaries; review code and scan dependencies. |
| Release | Review permissions, license obligations, build provenance, and unresolved risks. |
| Maintenance | Monitor alerts, triage reports, patch dependencies, and document remediation. |

For introductory computing examples, teach security concepts using simple, accurate patterns. Clearly label deliberately insecure demonstrations, explain the risk and safer alternative, and use isolated environments with synthetic data. Never require learners to expose credentials or attack real systems.

## Repository and account baseline

Apply the following to personal repositories as appropriate. Settings are not activated by adding documentation.

- Enable account multifactor authentication, preferably with passkeys or security keys; store recovery codes securely and review authorized applications and tokens periodically.
- Enable private vulnerability reporting on public repositories; verify the reporting form and security alert notifications.
- Enable dependency graph, Dependabot alerts and security updates, secret scanning, and push protection where available. Configure Dependabot version updates for the ecosystems actually used.
- Use a default-branch ruleset or branch protection to prevent unintended deletion and force pushes, and require established, reliable checks. For solo work, use a feasible review policy; do not claim independent review when none occurred.
- Set default Actions token permissions to read-only; grant only the permissions required for each workflow or job. Restrict allowed actions and enforce full SHA pinning where supported.
- Use CodeQL or other appropriate static analysis for supported software projects. Do not add irrelevant scanners simply to obtain badges.

## Dependency and workflow security

- Verify package names, publishers, versions, licenses, and purpose before installing dependencies. Review lockfile changes and remove unused packages.
- Pin third-party Actions to verified full commit SHAs, with version comments for maintainability. Review updates before merging and investigate security alerts even when automated checks pass.
- Use `pull_request` with read-only permissions for checks that process untrusted contributions. Do not run untrusted code in privileged workflows or expose secrets to forks. Avoid interpolating untrusted event content directly into shell scripts.
- Prefer short-lived credentials; avoid persistent personal access tokens in CI when the scoped `GITHUB_TOKEN` suffices. Disable checkout credential persistence when subsequent Git writes are unnecessary.
- Keep credentials out of source, logs, artifacts, screenshots, and AI prompts. Use approved secret stores; `.gitignore` is only a preventive convenience, not a security boundary.

## Automation in this repository

| Control | Implementation and limits |
| --- | --- |
| Dependabot | [.github/dependabot.yml](../../.github/dependabot.yml) checks Actions weekly; dependency graph and security updates are separate settings. |
| Dependency review | [Workflow](../../.github/workflows/dependency-review.yml) checks pull requests into `main` for introduced moderate or higher vulnerabilities across runtime, development, and unknown scopes. Enable the dependency graph before relying on it. Review licenses separately against project requirements. |
| OpenSSF Scorecard | [Workflow](../../.github/workflows/scorecard.yml) evaluates repository practices on pushes to `main` and weekly. Review the SARIF artifact in Actions; it is accessible according to repository artifact permissions. Direct Scorecard API publication and code-scanning upload are not configured. |
| Ownership | [CODEOWNERS](../../.github/CODEOWNERS) identifies the maintainer; it does not enforce independent review. |

For other repositories, copy or adapt these configurations to the actual default branch, package ecosystems, risk, and supported features. They are not inherited. Do not make a check required until it has run successfully and its limitations are understood. Scorecard is a diagnostic tool, not a certification or proof of safety; some results may not apply to documentation-only repositories. Its default token may not expose classic branch protection settings; prefer repository rulesets rather than adding an administrative token merely to improve a score.

## Incident response and verification

Follow the [security policy](../../SECURITY.md) for private reports. Prioritize containment, credential revocation, impact assessment, remediation, and verification. Document decisions and any remaining risk without disclosing sensitive details. Follow the [privacy standard](privacy.md) when personal information may be involved.

## References

- [NIST Secure Software Development Framework](https://csrc.nist.gov/projects/ssdf)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)
- [CISA Secure by Design](https://www.cisa.gov/securebydesign)
- [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use)
- [GitHub security and analysis settings](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-security-and-analysis-settings-for-your-repository)
- [OpenSSF Scorecard](https://github.com/ossf/scorecard-action)
