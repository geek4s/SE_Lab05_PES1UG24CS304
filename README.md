# SE Lab 5 — Static Code Analysis (PES1UG24CS304)

Static analysis of `support_ticket_tracker.py` (assigned repo:
`SETAPESU26/L5_58_support-ticket-tracker`) using **Pylint**, **Bandit**, and
**Flake8**.

## Results

| Tool | Before | After |
|------|--------|-------|
| Pylint | 5.00/10 | **10.00/10** |
| Flake8 | 12 issues | **0** |
| Bandit | 2 issues | **0** |

## Contents

| Path | What it is |
|------|------------|
| `support_ticket_tracker.py` | Cleaned, fixed script (still fully working) |
| `issues.md` | Documented issue table (what was found and how it was fixed) |
| `reflection.md` | Answers to the reflection questions |
| `reports/before/` | Pylint / Bandit / Flake8 reports on the original code |
| `reports/after/` | The same three reports after fixing |

## How it was done

1. Set up a virtual env and installed `pylint bandit flake8`.
2. Ran all three tools on the original file → `reports/before/`.
3. Fixed the issues in three tool-scoped commits (Bandit → Pylint → Flake8).
4. Re-ran all three tools → `reports/after/`.

## Reproduce

```bash
python3 -m venv venv && source venv/bin/activate
pip install pylint bandit flake8
python -m pylint support_ticket_tracker.py
python -m bandit -r support_ticket_tracker.py
python -m flake8 support_ticket_tracker.py
python support_ticket_tracker.py
```
