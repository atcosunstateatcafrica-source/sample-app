# GAD sample app

A tiny, made-up payments app for trying out GAD and GAD Connect. It started with **15 deliberate compliance problems** (below); they have now been fixed, using the safe patterns GAD recommends.
It is not meant to run. Never copy this code into a real project.

| # | File | Problem | GAD rule |
|---|------|---------|----------|
| 1 | app/config.py | Payment provider secret key written in the code | GAD-001 |
| 2 | app/config.py | Database password written in the code | GAD-001 |
| 3 | app/config.py | Sessions stay open for an hour of idling | GAD-006 |
| 4 | app/payments.py | Full card number written to the logs | GAD-003 |
| 5 | app/payments.py | BVN written to the logs | GAD-016 |
| 6 | app/payments.py | NIN written to the logs | GAD-016 |
| 7 | app/db.py | SQL built by pasting in user input (f-string) | GAD-022 |
| 8 | app/db.py | SQL built by pasting in user input (.format) | GAD-022 |
| 9 | app/users.py | Password hashed with MD5 | GAD-019 |
| 10 | app/users.py | Password stored as plain text | GAD-019 |
| 11 | app/crypto.py | DES encryption | GAD-024 |
| 12 | app/crypto.py | AES in ECB mode | GAD-024 |
| 13 | app/clients.py | HTTPS certificate checks turned off | GAD-002 |
| 14 | app/reports.py | Shell command built from input | GAD-013 |
| 15 | app/web.py | User text shown as raw HTML | GAD-025 |

The secrets are fake. yes none

## Policy documents

GAD also checks for policy documents when a kind of organisation is set in GAD Connect's rules:

- `docs/incident-response.md`: breach reporting deadlines (NDPC 72 hours, CBN 24 hours, ngCERT), telling affected people, the breach register
- `docs/data-retention.md`: how long each kind of data is kept, and how it is deleted
- `docs/vendor-register.md`: vendors that handle personal data, with signed data processing agreements

They are samples: replace the details with your own.
