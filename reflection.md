# Lab 5 — Reflection

> Note: these answer the standard static-analysis reflection prompts that match
> the lab's learning outcomes. If your handout lists the four questions with
> different wording, keep these answers and adjust the headings to match.

## 1. What kinds of issues did each tool detect, and how did their focuses differ?

The three tools overlap a little but mostly look at different things:

- **Pylint** was the broadest — the "code reviewer." It caught quality and design
  problems that would never stop the program from running: missing docstrings,
  the mutable default argument (`audit_log=[]`), the `global` statement, a
  non-snake_case function name, unused imports and variables, and refactoring
  suggestions like replacing `len()` truth tests and verbose `if/else` returns.
- **Flake8** was the "grammar/style checker." It focused on PEP 8: line length
  over 79 characters, trailing whitespace, bare `except`, and `== None`. Several
  of its findings overlapped with Pylint but under different codes (e.g. E711 ≈
  C0121, F401 ≈ W0611).
- **Bandit** was the "security guard." It ignored style entirely and flagged only
  security-relevant patterns: the `eval()` call (B307, Medium) and the
  `try/except/pass` that hid errors (B110, Low).

## 2. Which issue was most severe, and how did you prioritise?

The `eval()` call was the most severe, so I fixed it first. Passing any string to
`eval()` lets arbitrary Python run, which is a real remote-code-execution risk —
Bandit rated it Medium severity with High confidence. I prioritised strictly by
impact: security findings (Bandit) first, then correctness bugs (the mutable
default and the unhandled `KeyError` that crashed the program on a bad id), and
only then pure style. That ordering also matches the commit history: one commit
per tool, security → quality → style.

## 3. Were there overlapping, conflicting, or false findings? How did you decide what to fix?

There was a lot of **overlap** rather than conflict: `== None`, bare `except`, and
unused imports were each reported by two tools. Fixing the code once cleared both
reports, which is reassuring — the tools agree. The one place the tools
*disagreed* was line length: Pylint allows 100 characters by default while Flake8
allows 79, so a few lines passed Pylint but still failed Flake8 and had to be
wrapped. The only finding I judged not worth a code change was the
"too-many-arguments" refactor hint; instead of suppressing it I removed the
unnecessary `audit_log` parameter, which fixed the root cause and the hint at
once. Not every problem was tool-visible either — the crash on an unknown ticket
id only showed up when I actually ran the program, which is why running it (as the
README asks) still matters.

## 4. How does static analysis contribute to code quality, and what are its limits?

Static analysis raised an objective, repeatable bar: it found the security hole,
the shared-state bug, and a dozen style issues in seconds, without my having to
run every path. Getting Pylint to 10.00 and clearing Bandit and Flake8 forced the
code into a consistent, documented, safer shape that is easier for the next person
to read and maintain. Its limits are just as important, though: it reasons about
code *without executing it*, so it cannot catch logic errors like the unhandled
`KeyError`, wrong business rules, or bad test coverage. A clean report means the
code is tidy and free of known-dangerous patterns — not that it is correct. Static
analysis is a strong first line of defence that complements, but does not replace,
running the program, writing tests, and human review.
