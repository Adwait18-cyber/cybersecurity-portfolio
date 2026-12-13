# Cybersecurity Portfolio

A beginner-friendly, defensive cybersecurity learning portfolio. It contains small Python projects, safe sample data, documentation, and a study/evidence tracker.

> **Status:** Learning project. Verify each feature and test locally; do not claim unfinished work as completed.

## Projects

1. **CyberSentinel** — parses synthetic authentication logs and flags repeated failed logins.
2. **Password Checkup** — provides local password-quality feedback without storing or transmitting passwords.
3. **Network Fundamentals** — notes on IP addresses, DNS, ports, and defensive monitoring.
4. **Web Security Notes** — explanations of common web risks and mitigations.
5. **Evidence tracker** — records labs, write-ups, and project progress honestly.

## Quick start

Requires Python 3.10+.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m src.cybersentinel --input data/sample_auth.log --threshold 3
python -m src.password_checkup
pytest
```

Optional dashboard: `pip install -r requirements-dashboard.txt` then `streamlit run dashboard.py`.

## Repository structure

```text
src/       Python project code
data/      Synthetic sample authentication logs
tests/     Automated tests
docs/      Roadmap, fundamentals, methodology and evidence tracker
.github/   Automated test workflow
dashboard.py  Optional Streamlit dashboard
```

## Responsible use
- Use synthetic logs, your own devices, or systems for which you have explicit permission.
- Never upload passwords, tokens, private logs, personal data, or secrets.
- Do not scan, probe, or test public systems without written authorisation.
- This is an educational project, not a production security product.

## How to evaluate this project
- Follow the setup instructions and run the tests.
- Read the source and verify the detection logic.
- Review `docs/methodology-and-limitations.md`.
- See `docs/project-demonstration-checklist.md` before presenting a demo.
- Check `docs/2027-admissions-preparation.md` for the learning plan.

## Admissions note
This repository is evidence of learning, not an IIT admission requirement, guarantee, or IIT-endorsed project. Follow the official 2027 programme notice for eligibility and selection criteria.


I am a Class 12 student preparing for the 2027 admission cycle, with a growing interest in cybersecurity, secure software development, and computer science fundamentals.

## Current focus
- Learning Python and writing tests for small defensive-security tools.
- Studying networking, operating systems, Linux, and web-security fundamentals.
- Building projects with clear documentation, limitations, and reproducible test steps.
- Practising through authorised learning platforms and controlled local environments.

## Featured work

| Project | What it demonstrates |
|---|---|
| [Cybersecurity Portfolio](https://github.com/Adwait18-cyber/cybersecurity-portfolio) | Python log analysis, synthetic authentication events, tests, and defensive-security notes |
| [TryHackMe Learning & Flask Authentication](https://github.com/Adwait18-cyber/tryhackme) | Introductory learning record and a local educational Flask authentication application |

## Learning principles
- Only test systems I own or have explicit permission to assess.
- Do not publish secrets, personal data, or sensitive logs.
- Document what I actually built, tested, and understood.
- Treat security as a discipline of prevention, verification, and responsible disclosure.

## 2027 preparation
I am preparing for the 2027 admissions process. I will follow the official programme's published eligibility, entrance-test syllabus, dates, and selection criteria when released. My GitHub projects are evidence of learning, not a claim of admission eligibility or an IIT endorsement.

## Contact
For project discussions, please use GitHub issues or discussions where enabled.