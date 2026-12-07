# Security Policy

## Reporting a vulnerability

Do not open a public GitHub issue for security bugs, leaked credentials, or safety bypasses.

Report issues privately through **GitHub Security Advisories** (under the repository's **Security** tab -> **Report a vulnerability**). Include clear steps to reproduce the issue and what impact you observed.

## Secrets and credentials

- Never commit `.env` files, `.key` or `.pem` files, tokens, or `credentials/` folders.
- Only `.env.example` (with empty or clearly fake placeholder values) belongs in version control.
- VectoSpec's `tools/doctor.py` checks that secret environment files are ignored by Git and never tracked.

## Core safety guarantees

VectoSpec is designed to fail closed when uncertain:

- **No silent risky actions:** Deploying to production, spending money, deleting data, or sending external messages always stops and asks the owner first.
- **Permission checks stay separate:** Workflow routing (`debug`, `change_request`, `continue`) never overrides safety or permission gates.
- **No external telemetry or model SDKs:** Tools run locally using Python's standard library and never send private project state to external providers.
- **Strict file and log privacy:** Decision logs record actions and metadata without writing raw private state.
