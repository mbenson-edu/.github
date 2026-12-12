# Security policy

Security is part of responsible computing education and professional software development. These personal repositories aim to model proportionate security practices; they are not production services or an institutional security reporting channel.

## Scope and supported work

Unless a repository specifies otherwise, security maintenance focuses on its current default branch and explicitly supported releases. Archived projects, historical teaching examples, and experimental work may not receive fixes. Educational examples that intentionally demonstrate insecure practices should be clearly labeled and isolated from real systems and data. No response-time or maintenance guarantee is implied.

## Reporting a vulnerability privately

Do not disclose vulnerabilities, credentials, personal information, or sensitive reproduction details in public issues, discussions, pull requests, or commit messages.

1. In the affected repository, open the **Security** or **Security and quality** tab, select **Advisories**, and use **Report a vulnerability** if available. Complete the private reporting form.
2. If private reporting is unavailable, use a private maintainer contact listed on the [GitHub profile](https://github.com/mbenson-edu), if available.
3. If neither channel is available, open a minimal public issue requesting a private security contact. Do not include vulnerability details or identifying information in that issue.

Include the affected repository, version or commit, a summary, reproducible steps using safe test data, expected and actual behavior, potential impact, and any suggested mitigation. Identify uncertainty and redact secrets and personal information even in private reports. A Common Weakness Enumeration (CWE) identifier is welcome if known, but not expected from beginning learners.

Report institutional systems, course platforms, and student records through the institution's official security or privacy channels. Use the affected provider's reporting process for vulnerabilities in third-party services.

## Coordinated disclosure

Only test systems and data you are authorized to access. Avoid disruption, accessing other people's data, or modifying systems without permission. This policy does not authorize testing third-party systems. Stop testing if sensitive information becomes accessible and report the minimum necessary evidence privately.

The maintainer will review reports as capacity permits, assess scope and severity, prioritize mitigation, verify fixes, and coordinate disclosure and acknowledgment when appropriate. Please allow an opportunity to address a confirmed vulnerability before publishing technical details. GitHub security advisories may be used where appropriate. No fixed remediation deadline or bounty is offered.

## Exposed secrets and personal data

If you control an exposed credential, revoke or rotate it immediately. Notify affected owners privately and follow applicable incident reporting procedures. Removing a file from the latest commit does not remove it from Git history, forks, or cached copies. Coordinate any history cleanup and verify that the credential is invalidated. Do not repost the secret as evidence.

## Secure development

See the [security standard](https://github.com/mbenson-edu/.github/blob/main/docs/standards/security.md) and [privacy standard](https://github.com/mbenson-edu/.github/blob/main/docs/standards/privacy.md) for development, data protection, and repository configuration practices.

## References

- [GitHub private vulnerability reporting](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/report-privately)
- [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use)
- [CISA Secure by Design](https://www.cisa.gov/securebydesign)
