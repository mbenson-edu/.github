# Contributing

Constructive contributions from educators, students, and computing professionals are welcome. Small, well-explained improvements are preferred over broad changes without a clear purpose.

## Before contributing

- Read the target repository's README, license, and local instructions.
- Search existing issues and pull requests to avoid duplication.
- Open an issue before substantial changes to scope, learning objectives, assessment behavior, dependencies, or public interfaces.
- Follow the [code of conduct](https://github.com/mbenson-edu/.github/blob/main/CODE_OF_CONDUCT.md).
- For graded coursework, follow your instructor's submission and AI-use rules. Do not contribute active assignment solutions to public course repositories.

## Development workflow

1. Fork the repository if you do not have write access.
2. Create a focused branch from the current default branch.
3. Make the smallest coherent change that addresses the problem.
4. Run the relevant tests, linting, and documentation checks.
5. Review the diff for accuracy, security, privacy, accessibility, and licensing.
6. Commit with a clear message and open a pull request describing the change, rationale, verification, and any remaining limitations.
7. Respond to review comments and update the change as needed.

Use descriptive branch names, such as `docs/improve-setup` or `fix/input-validation`. Prefer imperative commit subjects, such as `docs: clarify setup instructions`. Separate unrelated changes.

## Verification before review

For changes to this community standards repository, follow the [CI guide](https://github.com/mbenson-edu/.github/blob/main/.github/ci/README.md). Run relevant repository configuration, Markdown, link, documentation command and regression checks. If changing a validator or workflow, test both expected behavior and failures. State which checks could not run; do not treat a skipped check as passing. For other repositories, follow their local validation instructions. Do not execute arbitrary commands from untrusted documentation merely to verify syntax.

## Contribution quality

Code should be readable, maintainable, tested, and appropriate for its intended learning level. Documentation should be concise, accessible, and verifiable. Explain why a change is needed, not only what changed. Include relevant references and acknowledge borrowed material. For AI-assisted contributions, disclose material assistance and verify the resulting work yourself.

Follow the [accessibility standard](https://github.com/mbenson-edu/.github/blob/main/docs/standards/accessibility.md) for changes to documentation, educational resources, and user-facing software. Review the accessibility impact of each change, perform applicable manual and automated checks, and describe any untested areas or known barriers in the pull request. See the [accessibility statement](https://github.com/mbenson-edu/.github/blob/main/ACCESSIBILITY.md) for reporting barriers.

Do not include credentials, private student data, restricted assessment materials, or proprietary institutional content. Use synthetic examples. Follow the [professional standards](https://github.com/mbenson-edu/.github/tree/main/docs/standards) for details.

## Security and privacy

Follow the [security standard](https://github.com/mbenson-edu/.github/blob/main/docs/standards/security.md) and [privacy standard](https://github.com/mbenson-edu/.github/blob/main/docs/standards/privacy.md). Verify new dependencies and their licenses, use least privilege, review AI-generated code for security defects, and test relevant failure cases. Never include sensitive data in public contributions. Report vulnerabilities privately using the [security policy](https://github.com/mbenson-edu/.github/blob/main/SECURITY.md), not a public issue or pull request.

## Licensing and review

By submitting a contribution, you confirm that you have the right to submit it under the target repository's applicable license and have identified any third-party material or different terms. If licensing is unclear, discuss it before submitting. A contribution does not imply that it will be accepted.

The maintainer reviews contributions as time permits. Automated checks support review but do not replace judgment. No response-time or maintenance commitment is implied unless a repository explicitly provides one.
