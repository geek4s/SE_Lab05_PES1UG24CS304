# Lab 5 — Static Code Analysis: Issues Found & Fixed

**File analysed:** `support_ticket_tracker.py`

## Summary (before → after)

| Tool | Before | After |
|------|--------|-------|
| Pylint | 5.00/10 | **10.00/10** |
| Flake8 | 12 issues | **0 issues** |
| Bandit | 2 issues (1 Medium, 1 Low) | **0 issues** |

Full tool output is in `reports/before/` and `reports/after/`.

## Documented issues

Line numbers refer to the original file (`reports/before/`). High/medium
severity findings are listed first.

| Issue | Type | Tool(s) | Line(s) | Description | Fix Approach |
|-------|------|---------|---------|-------------|--------------|
| Use of `eval()` | Security | Bandit B307 (Medium) | 92 | `eval()` on a string can execute arbitrary code | Removed the `eval()` call and the `RUN_UNSAFE_DEMO` block entirely (and the now-unused `os` import) |
| Bare `try/except/pass` | Security / Bug | Bandit B110 (Low), Pylint W0702, Flake8 E722 | 24 | `assign_ticket` silently swallowed every exception, hiding real errors | Replaced with an explicit `if ticket_id not in TICKETS: return False` membership check |
| Mutable default argument | Bug | Pylint W0102 | 10 | `audit_log=[]` is shared across all calls, so audit entries leak between tickets | Removed the accumulator parameter; audit lines now go through the module logger (also clears the too-many-arguments finding R0913/R0917) |
| Unhandled `KeyError` on unknown id | Bug (not tool-flagged) | Found by running the program | 27, 64 | Entering a ticket id that does not exist crashed `update_status` / `closeTicket` | Added membership guards that return `None` / `False` for unknown ids |
| Comparison to `None` with `!=` | Bug / Style | Pylint C0121, Flake8 E711 | 37 | `status != None` compares by value, not identity | Changed to `status is not None` |
| `open()` without `with` / encoding | Reliability | Pylint R1732, W1514 | 46, 53 | Files are left open if an error occurs; encoding is platform-dependent | Used `with open(path, ..., encoding="utf-8")` |
| `global` statement in `load_tickets` | Maintainability | Pylint W0603 | 52 | Rebinding the module global makes data flow hard to follow | Mutate `TICKETS` in place with `.clear()` + `.update()` |
| Non-snake_case function name | Style | Pylint C0103 | 66 | `closeTicket` breaks PEP 8 naming | Renamed to `close_ticket` |
| Unused imports / variable | Cleanliness | Pylint W0611/W0612, Flake8 F401/F841 | 4, 5, 84 | `sys`, `random`, and the local `count` were never used | Removed them |
| Missing docstrings | Maintainability | Pylint C0114/C0116 | module + every function | No module or function documentation | Added concise docstrings |
| Overly broad / f-string logging & formatting | Style | Pylint W1203, C0209 | 16, 85 | `%`-formatting where an f-string is clearer; eager f-string inside `logging` | Use f-strings for plain strings and lazy `%` args for logging |
| Line too long / trailing whitespace | Style | Flake8 E501, W291; Pylint C0301, C0303 | 10, 14, 63, 71, 79, 80, 84 | Lines over 79 chars and trailing whitespace | Expanded the ticket dict, wrapped long lines, stripped whitespace |
| `len()` as a truth test | Style | Pylint C1802 | 60 | `if not len(TICKETS)` is unidiomatic | Use `if not TICKETS` |
| `if/else` returning booleans | Style | Pylint R1703/R1705 | 71 | `is_open` used a verbose if/else | Single `return ... in ("open", "in_progress")` |
| Unused `notify` argument | Style | Pylint W0613 | 20 | `assign_ticket(notify=...)` was ignored | Implemented it: logs a notification when `notify=True` |

**At least four issues fixed:** yes — all Bandit findings cleared, Pylint raised
from 5.00 to 10.00, and all Flake8 issues resolved. The program still performs
its original job (creating, assigning, updating, reporting, and saving tickets).
