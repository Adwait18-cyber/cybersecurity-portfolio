# Cybersecurity Portfolio

A beginner-friendly, defensive cybersecurity learning portfolio. It contains small Python projects, safe sample data, documentation, and a study/evidence tracker.

> **Status:** Starter portfolio. Run the projects, understand the code, add your own improvements, and update the evidence tracker before presenting this as your work. Do not claim unfinished items as completed.

## Projects

1. **CyberSentinel** — parse synthetic authentication logs and flag repeated failed logins.
2. **Password Checkup** — give local password-quality feedback without storing or transmitting passwords.
3. **Network Fundamentals** — a learning notebook/documentation project about IP addresses, DNS, ports, and defensive monitoring.
4. **Web Security Notes** — safe explanations of common web risks and their mitigations.
5. **Portfolio evidence tracker** — record labs, certificates, write-ups, and project progress honestly.

## Quick start

Requires Python 3.10+.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
python -m src.cybersentinel --input data/sample_auth.log --threshold 3
python -m src.password_checkup
pytest
```

Optional dashboard:

```bash
pip install -r requirements-dashboard.txt
streamlit run dashboard.py
```

## Repository structure

```text
cybersecurity-portfolio/
├── README.md
├── LICENSE
├── requirements.txt
├── requirements-dashboard.txt
├── pyproject.toml
├── dashboard.py
├── src/
│   ├── __init__.py
│   ├── cybersentinel.py
│   └── password_checkup.py
├── data/
│   └── sample_auth.log
├── tests/
│   ├── test_cybersentinel.py
│   └── test_password_checkup.py
├── docs/
│   ├── learning-roadmap.md
│   ├── network-fundamentals.md
│   ├── web-security-notes.md
│   ├── methodology-and-limitations.md
│   └── evidence-tracker.md
└── .github/workflows/tests.yml
```

## Responsible-use rules

- Use only synthetic logs, your own devices, or systems for which you have explicit permission.
- Never upload passwords, tokens, private logs, personal data, or secrets.
- Do not scan, probe, or test public systems without written authorisation.
- Report security issues through the organisation's published disclosure process.
- This project is educational; it is not a production security product.

## How to make this portfolio credible

- Run the tests and include the results in your project notes.
- Explain each function in your own words.
- Add a short design decision and limitation for each project.
- Make small, meaningful commits as you learn.
- Add screenshots only after running the application yourself.
- Link only certificates and labs you actually completed.

## Admissions note

This is a learning portfolio, not an IIT admission requirement or guarantee. Check the official programme and admissions pages for the current eligibility and selection process. Never represent this repository as an IIT-endorsed project.
