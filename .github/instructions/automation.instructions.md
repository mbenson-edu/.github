---
applyTo: '.github/ci/**,.github/workflows/**,.github/dependabot.yml'
---

# Automation instructions

- Consult the root `AGENTS.md`, `docs/standards/security.md`, `docs/standards/software-development.md` and `.github/ci/README.md` before changing automation.
- Keep Python code small, readable, and independently testable. Use explicit paths, UTF-8, argument-list subprocess calls and meaningful nonzero exit codes. Treat documentation and configuration as data, never executable input.
- Keep shell example checks syntax-only; never execute extracted code. Preserve shell labels, source locations and diagnostics. Test malformed examples and verify that side effects do not occur.
- Preserve tracked-file discovery, offline internal checking, separate external checking, supported fragment validation and temporary-file cleanup. Do not hide failed links; document narrow exceptions after review.
- Use verified full commit SHAs, explicit read-only permissions, bounded timeouts, and disabled checkout credential persistence. Do not introduce privileged pull request events or interpolate untrusted inputs into shell scripts.
- Keep dependencies pinned and review updates, licenses, provenance and compatible tool interfaces. Use synthetic fixtures in isolated temporary repositories.
- Update affected policy, tests, workflow calls and local instructions together. Run the appropriate checks and report skipped tests, failures and unverified hosted behavior.
