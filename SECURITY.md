# Security Policy

## Supported Versions

We actively support security updates for the following versions:

| Version | Supported          |
| ------- | ------------------ |
| 2.0.x   | :white_check_mark: |
| 1.0.x   | :x:                |

## Reporting a Vulnerability

If you discover a security vulnerability in this project, **please do not open a public issue**.

### Preferred Method

Use [GitHub's private vulnerability reporting](https://docs.github.com/en/code-security/security-advisories/guidance-on-reporting-and-writing-information-about-vulnerabilities/privately-reporting-a-security-vulnerability) to submit your report securely.

### Process

Once a vulnerability report is received, the maintainers will:

1. **Confirm** receipt of the report within 48 hours.
2. **Investigate** the vulnerability and assess its impact.
3. **Prepare** a fix and coordinate a release timeline.
4. **Release** the security patch and credit the reporter (unless anonymity is requested).

## Security Best Practices

This project follows these security practices:

- **Dependency auditing** — CI runs `pip-audit` on every push and PR.
- **Automated updates** — Dependabot monitors and proposes dependency updates weekly.
- **Least-privilege CI** — GitHub Actions workflows use minimal required permissions.
- **No secrets in code** — No hardcoded credentials, API keys, or tokens.
