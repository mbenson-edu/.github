# Security policy

## Supported work

Unless a repository states otherwise, security review focuses on its current maintained default branch and any explicitly supported releases. Archived, experimental, and instructional projects may not receive fixes. These personal repositories are not production services and have no guaranteed support SLA.

## Reporting a vulnerability

Do not publish exploit details, credentials, personal information, or sensitive proofs of concept in issues, discussions, or pull requests.

1. Use the affected repository's **Security** tab and select **Report a vulnerability** when private vulnerability reporting is enabled.
2. If it is unavailable, use a private maintainer contact listed on the [GitHub profile](https://github.com/mbenson-edu), if available.
3. If neither option is available, open a minimal public issue requesting a private security contact. Do not describe the vulnerability in that issue.

Include the affected repository and version or commit, a concise description, conditions needed to reproduce the issue, likely impact, and suggested mitigation if known. Use the minimum evidence necessary and redact sensitive information.

## Responsible disclosure

Only test systems and data you are authorized to access. Avoid disrupting services, accessing other people's data, or modifying systems without permission. Coordinate disclosure with the maintainer so a fix can be evaluated before technical details are published. The maintainer will triage reports as capacity permits and communicate next steps when possible.

If a report concerns an institution's systems or student records, use its official security or privacy reporting channels rather than this repository. For exposed credentials, revoke or rotate them immediately; removing a file from the latest commit is not sufficient.

## References

- [GitHub private vulnerability reporting](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/report-privately)
- [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use)
