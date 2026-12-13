# Cybersecurity Portfolio

[![Python tests](https://github.com/Adwait18-cyber/cybersecurity-portfolio/actions/workflows/tests.yml/badge.svg)](https://github.com/Adwait18-cyber/cybersecurity-portfolio/actions/workflows/tests.yml)

A beginner-friendly, defensive cybersecurity learning portfolio containing small Python projects, synthetic sample data, automated tests, and study documentation.

> **Learning status:** These are educational projects. Run the code and tests yourself, understand the implementation, and document any changes you personally make.

## Featured projects

1. **CyberSentinel** — analyses synthetic authentication logs and flags repeated failed-login patterns.
2. **Password Checkup** — gives local password-quality feedback without storing or transmitting passwords.
3. **Network fundamentals** — notes on IP addresses, DNS, ports, and defensive monitoring.
4. **Web security notes** — explanations of common web risks and defensive mitigations.
5. **Evidence tracker** — a template for recording labs, write-ups, and project progress honestly.
6. **File Integrity Monitor** — creates a local SHA-256 baseline and reports added, modified, and deleted files.

## Quick start

Requires Python 3.10 or newer.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m src.cybersentinel --input data/sample_auth.log --threshold 3
python -m src.password_checkup
python -m src.file_integrity_monitor init ./example_directory
python -m src.file_integrity_monitor check ./example_directory
pytest
```

Optional dashboard:

```bash
pip install -r requirements-dashboard.txt
streamlit run dashboard.py
```

## Portfolio website

A responsive, accessible static portfolio website is included in `site/`.

Preview it locally from the repository root:

```bash
python -m http.server 8000 --directory site
```

Then open `http://localhost:8000` in your browser. The site links to the source code and documentation for each featured project. It is a static site and does not collect visitor data.

## Repository structure

```text
src/       Python project code, including the file-integrity monitor
data/      Synthetic sample authentication logs
tests/     Automated tests
docs/      Roadmap, fundamentals, methodology, and evidence tracker
site/      Responsive static portfolio website
.github/   Automated test workflow
dashboard.py  Optional Streamlit dashboard
```

## Other student work

- [Student STEM Lab](https://github.com/Adwait18-cyber/adwaitmankeshwar48) — mathematics and physics learning tools written in Python.
- [TryHackMe learning and Flask project](https://github.com/Adwait18-cyber/tryhackme) — introductory learning record and a local educational authentication application.

## Responsible use

- Use synthetic logs, your own devices, or systems for which you have explicit permission.
- Never upload passwords, tokens, private logs, personal data, or secrets.
- Do not scan, probe, or test public systems without written authorisation.
- This is an educational project, not a production security product.

## How to evaluate this project

- Follow the setup instructions and run the tests.
- Read the source and verify the detection logic.
- Review [methodology and limitations](docs/methodology-and-limitations.md) and the [File Integrity Monitor guide](docs/file-integrity-monitor.md).
- Use the [project demonstration checklist](docs/project-demonstration-checklist.md).
- See the [2027 learning and admissions preparation notes](docs/2027-admissions-preparation.md).

## Admissions note

This repository is evidence of personal learning only. It is not an IIT admission requirement, guarantee, or IIT-endorsed project. Follow official programme notices for eligibility and selection criteria.
