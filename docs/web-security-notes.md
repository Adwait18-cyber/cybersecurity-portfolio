# Web Security Notes

This document focuses on recognition and prevention, not exploitation.

| Risk area | What it means | Defensive measures |
|---|---|---|
| Injection | Untrusted input is interpreted as a command or query | Parameterised queries, input handling, least privilege |
| Cross-site scripting (XSS) | Untrusted content executes in a user's browser | Context-aware output encoding, safe templating, CSP |
| Broken access control | Users can access resources beyond their permissions | Server-side authorisation checks, deny by default, tests |
| Weak authentication | Account access is not adequately protected | MFA, rate limits, secure recovery, password managers |
| Sensitive-data exposure | Private data is inadequately protected | Minimise collection, TLS, encryption at rest, access controls |
| Security misconfiguration | Unsafe defaults or unnecessary features remain enabled | Harden configuration, patch, review settings |

## Study task
For each row, write a short example in a toy application and explain the mitigation. Keep all experiments local or inside an authorised training lab.
