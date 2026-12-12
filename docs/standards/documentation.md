# Documentation

Documentation should help its intended audience understand, use, maintain, and evaluate a project. Apply the seven Cs: clear, concise, concrete, correct, coherent, complete, and courteous communication.

## Writing practices

- Identify the audience, purpose, prerequisites, and expected result.
- Prefer plain language, active voice, short paragraphs, and descriptive headings.
- Define unfamiliar technical terms and use consistent terminology.
- Separate required steps, optional improvements, assumptions, and limitations.
- Use ordered lists for sequences and unordered lists for independent items.
- Present commands in fenced code blocks with language identifiers; state the shell, working directory, and prerequisites when they matter.
- Use accessible tables only for information that benefits from comparison.
- Cite authoritative sources, verify links and examples, and identify versions or dates when technical behavior can change.

## Repository documentation

Each repository should have a README that explains its purpose, audience, status, setup or usage, support, and license. For educational resources, include learning objectives, intended level, prerequisites, and how learners can verify progress. For professional portfolio work, explain individual contributions and support claims with authorized evidence.

Keep detailed material in appropriately named files or folders. Link to a canonical source instead of maintaining multiple copies of the same guidance. Prefer relative links within a repository; use absolute canonical links for community health files that may be displayed in another repository.

## Review and maintenance

Check grammar, spelling, accuracy, accessibility, Markdown rendering, links, and consistency with code and requirements. Update documentation with the change it describes. Use changelogs or release notes when changes affect users. Retire outdated information rather than presenting it as current.

## Documentation as code

Keep one physical line per prose paragraph or list item and use soft wrapping in the editor. Use language-labeled fences for commands; distinguish runnable examples from transcripts, output and incomplete fragments. Validate syntax with the applicable parser without executing untrusted documented commands. Functional verification is a separate activity in an appropriate test environment.

Automate Markdown style, local file and supported heading links, and periodic external link checks. Include relevant form text in link coverage. Report unavailable or unverified destinations and review exceptions rather than masking failures. See the [CI guide](../../.github/ci/README.md).

## References

- [GitHub Markdown documentation](https://docs.github.com/en/get-started/writing-on-github)
- [Accessibility](accessibility.md)
