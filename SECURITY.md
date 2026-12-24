# Security policy

## Reporting a vulnerability

Do not open a public issue for a suspected vulnerability. Report it privately
through GitHub's private vulnerability reporting:

https://github.com/docxology/py-CIPro/security/advisories/new

If that form is unavailable, contact the maintainer privately through GitHub
([@docxology](https://github.com/docxology)) rather than posting details in a
public issue. Never include credentials, keys, cloud tokens, or private data in
issues, discussions, pull requests, or logs. Redact sensitive values before
sharing diagnostics.

## Scope

The following surfaces are in scope:

- Wolfram Cloud credentials configured with `WOLFRAM_CLOUD_CONSUMER_KEY`,
  `WOLFRAM_CLOUD_CONSUMER_SECRET`, and `WOLFRAM_CLOUD_OWNER`.
- The loopback dashboard HTTP service (`py-cipro-dashboard`) and its request
  validation.
- The Wolfram Cloud deployment script and its authentication checks
  (`src/py_cipro/cloud_resources/deploy.wl`).
- Archive extraction, pinned release verification, and Python-to-WXF handling.

## Supported versions

Security fixes are applied to the latest released version on the `main` branch.
