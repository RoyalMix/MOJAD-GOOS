# Tracked Environment File Incident Checklist

For authorized repository and security maintainers. Do not copy secret values
into issues, pull requests, logs, chat, or this checklist.

- [ ] Restrict access to incident evidence and record the affected commit SHAs.
- [ ] Treat every potentially live value in tracked environment files as
      compromised; do not test it by attempting a login or provider request.
- [ ] Identify the responsible credential owner and affected systems using
      approved secret-management records, not by publishing file contents.
- [ ] Revoke and rotate affected database, session/JWT, Pi, SMTP, Redis, and
      other provider credentials through their authorized control planes.
- [ ] Invalidate affected sessions and tokens where supported; assess whether
      users or providers require notification.
- [ ] Review provider and infrastructure audit records for suspicious use.
- [ ] Remove credential-bearing content from repository history only through
      an approved, coordinated incident procedure; coordinate with maintainers
      and account for existing clones and forks.
- [ ] Keep local environment files untracked and store runtime values only in
      approved secret-management systems.
- [ ] Verify scanners and repository protections are enabled, then document
      actions, owners, evidence references, and completion dates without
      including credential values.
- [ ] Obtain security-owner approval before closing the incident.
