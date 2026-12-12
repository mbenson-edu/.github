# Software development

Model sound software engineering practices while matching the complexity of the solution to the project and the learner's current knowledge. Favor clarity and correctness over cleverness or unnecessary abstraction.

## Development process

1. **Understand:** identify the problem, users, requirements, constraints, and security and privacy needs.
2. **Design:** plan the simplest viable solution, identify trust boundaries and misuse cases where applicable, and define relevant test cases.
3. **Implement:** make small, readable changes using appropriate conventions.
4. **Verify:** test expected behavior, boundaries, invalid input, and failures.
5. **Review:** assess correctness, maintainability, security, and accessibility.
6. **Maintain:** document decisions, fix defects, monitor security alerts, and update dependencies.

Iterate as new information becomes available. For instructional work, use concepts consistent with the learning objectives; do not introduce advanced patterns only to shorten a beginner's solution.

## Engineering practices

- Apply KISS (keep it simple) and DRY (avoid unnecessary duplication) without prematurely abstracting code. Name variables and functions meaningfully.
- Separate responsibilities and use consistent formatting and language-specific conventions, such as [PEP 8](https://peps.python.org/pep-0008/) for Python.
- Validate input at appropriate boundaries, handle errors predictably, and avoid exposing sensitive details in logs.
- Keep secrets outside version control; use trusted dependencies and supported runtime versions. Document environment setup and pin dependencies as appropriate.
- Write deterministic tests where practical; test behavior rather than merely achieving a coverage percentage. Use automation to detect regressions.
- Review changes using version control and record important trade-offs.

Apply the [security standard](security.md) and [privacy standard](privacy.md) throughout the lifecycle. Match security testing to risk and learner readiness; verify dependency changes and AI-generated code before acceptance.

## Continuous integration and delivery

Use automated checks to provide repeatable feedback before merging. Separate configuration from implementation, document tool versions and test the automation itself. Use small deterministic fixtures, test negative cases and propagate failures without weakening coverage. Distinguish offline checks from network-dependent checks. Run deployment or privileged operations only when justified and explicitly configured. A documentation-only repository does not require a deployment pipeline.

The [CI implementation](../../.github/ci/README.md) demonstrates these practices with repository policy validation, syntax-only examples, link checks and regression tests. Review dependencies, workflow permissions and action pins as part of change review.

## Definition of done

A change is ready when its requirements are addressed, relevant checks pass, documentation is updated, sources and material AI assistance are acknowledged, and remaining risks or untested behavior are documented. A green CI run alone is not evidence that all requirements or security concerns are satisfied.

## References

- [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use)
- [Responsible AI](responsible-ai.md)
- [Repository standards](repository-standards.md)
