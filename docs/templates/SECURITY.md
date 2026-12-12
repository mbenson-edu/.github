# Repository security policy template

Copy the example inside the code fence to the target repository's root `SECURITY.md`. Replace bracketed instructions with verified information. Delete inapplicable sections, enable the reporting mechanism, and verify contact options before publication. Do not promise response times or security coverage you cannot provide.

```markdown
# Security policy

## Scope and supported versions

[Identify maintained branches, releases, relevant components, and exclusions. Explain whether the project is instructional, experimental, or production-oriented.]

## Reporting a vulnerability

[Identify a verified private reporting channel, preferably GitHub private vulnerability reporting if enabled. Provide a safe fallback that does not require public disclosure of sensitive details.]

Include the affected version, description, safe reproduction steps, impact, and any suggested mitigation. Do not include credentials, personal information, or restricted materials. Never disclose sensitive details in public issues or pull requests.

## Coordinated disclosure

Only test systems and data you are authorized to access. Avoid disruption and use synthetic data. Coordinate disclosure with the maintainer so an appropriate fix can be evaluated before technical details are published.

[Describe realistic triage, mitigation, and acknowledgment practices. Do not invent a bounty or guaranteed response time.]

## Exposed credentials and personal information

Revoke or rotate exposed credentials immediately if you control them. Notify affected owners through authorized private channels. Removing a file from the latest commit is not enough to remove it from history or copies.

## References

[Link to project-specific security guidance and any relevant canonical standards.]
```

See the [account security standard](../standards/security.md), [privacy standard](../standards/privacy.md), and [default security policy](../../SECURITY.md). A repository-local security policy overrides the inherited default.
