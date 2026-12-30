# SWE311 Lab 3 Starter Repository

Starter repository for **FUTM SWE311 — Lab 3: The Open-Source Development Process & CI/CD Workflows**.

## What's Inside
- `validator.py` — Sample validation module.
- `test_validator.py` — Unit tests for the validation module.
- `.github/workflows/ci.yml` — Runs `flake8` linting and `unittest` checks on every Pull Request to `main`.

## Run Locally
```bash
pip install flake8
flake8 .
python -m unittest discover -v
```
