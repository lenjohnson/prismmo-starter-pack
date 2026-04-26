# UK Tax Calculator (CLI)

A small command line tool that estimates self-employed annual tax
and National Insurance for the UK 2024/25 and 2025/26 tax years.

## Overview

The tool takes an annual gross income, allowable expenses, and
pension contributions, and prints a breakdown of estimated tax and
NI owed. Built as the CLI variant of the assignment brief, because
the calculation logic is the part I wanted to focus on, not the UI.

Written in Python. Runs from the terminal. No external dependencies
beyond the standard library and pytest for tests.

## Problem and requirements

The brief asks for a calculator that a self-employed business owner
can trust. Trust comes from the breakdown.

What that meant for me:

- Apply income tax bands correctly, including the personal
  allowance taper above £100,000.
- Apply Class 4 National Insurance bands.
- Class 2 NI is no longer paid by most self-employed people from
  2024/25, so I implemented it as zero by default but kept the
  function in case the rule changes back.
- Show the bands in the output, not just a total figure.

I assumed:

- Standard personal allowance only. No marriage allowance, no blind
  person's allowance, no Scottish or Welsh rates.
- The user enters figures already net of allowable expenses, except
  pension. Pension is handled by the calculator.

## User stories

- As a sole trader, I want to enter my gross income and expenses,
  so that I can see my estimated tax bill.
- As a sole trader, I want to see how my income is split across
  tax bands, so that I can sanity check the figure.
- As a sole trader, I want to choose the tax year, so that I can
  compare last year and this year.

## Design and planning

I chose Python because it is the language the unit teaches and
because the standard library was enough.

The architecture is two modules:

- `tax.py` holds the rule data (bands, rates, thresholds) per tax
  year and the calculation functions.
- `cli.py` handles input and output.

Rule data is held as a dictionary keyed by tax year. Adding a new
year is one dictionary entry, not a code change. I considered
using a small JSON file instead and decided against it for v1
because the data fits on one page and reading it inline is easier
than loading a file.

I rejected building the web UI variant. The brief allows the CLI
variant. The calculation is the hard part. The UI would have eaten
time without adding to the marking.

## Features

- Calculate income tax for 2024/25 and 2025/26.
- Apply the personal allowance taper above £100,000.
- Calculate Class 4 NI for the same years.
- Show a per-band breakdown of how each figure was reached.
- Switch tax year via a `--year` CLI flag.
- Pytest test suite covering bands, taper, and zero-income.

Not built:

- Class 2 NI is wired in but always returns zero, because the rule
  changed for 2024/25.
- No Scottish or Welsh rates.
- No JSON output mode (was on the plan, dropped to make the
  deadline).

## AI-assisted development

I used Claude as my main tool, plus a couple of GitHub Copilot
suggestions in the editor.

**Prompt 1.** "I need to apply UK personal allowance taper above
£100,000. The taper reduces the allowance by £1 for every £2 of
income over the threshold. Show me how to implement this in Python
and where I am likely to get it wrong."

What came back was a function that applied the taper but used a
plain `if` for the cutoff at £125,140. I kept the structure but
rewrote the function to use `max(0, ...)` so the allowance never
goes negative, which the AI version did not protect against. I
caught this in testing.

**Prompt 2.** "Here is my tax band calculator [pasted code].
Critique it as if you were marking a student submission."

Useful response. It pointed out that I was iterating bands but not
clamping the upper edge of the final band to the income figure, so
high incomes would over-count the additional rate band by a small
amount. I had not noticed. I added a test for £200,000 income that
caught this and rewrote the band loop.

**Prompt 3 (rejected).** I asked for the rule data for both tax
years. The output had the 2024/25 personal allowance correct but
used outdated NI thresholds from 2023/24. I checked against gov.uk
and rewrote the data myself. Lesson: do not trust AI for specific
numerical rules without checking the source.

## Development and key decisions

**Decision 1: rule data as a dict, not a JSON file.** Easier to
read, easier to test, no I/O in the calculation path. If I add a
third tax year, I will revisit.

**Decision 2: function-per-rule, not class-per-rule.** I considered
a `TaxYear` class with methods. I went with plain functions because
the calculation is stateless and the test setup was simpler. If
the calculator grows to handle Scottish rates, a class might earn
its keep.

**Decision 3: rejected the web UI variant.** Calculation logic is
where the marks are. UI work would have pulled time away from edge
cases and tests.

**Decision 4: kept Class 2 NI as a function returning zero.** If
HMRC reverses the 2024/25 rule, swapping it back is one line.
Worth the cost of an "always zero" function in the codebase.

## Testing

Tests live in `tests/test_tax.py`. Run with `pytest`.

Covered:

- Basic band calculation (£30,000 income).
- Personal allowance taper at £110,000 and £130,000.
- High income (£200,000) for the additional rate band edge.
- Zero income.
- 2024/25 vs 2025/26 comparison case.

Not covered:

- The CLI argument parsing. The CLI is thin and was tested
  manually.
- Class 4 NI lower band edge (this is a known gap).

## Deployment

Clone the repo. From the repo root:

```
python cli.py --income 35000 --expenses 2000 --year 2024-25
```

To run the tests:

```
pytest
```

Python 3.10 or later.

## Reflection

Two things I would do differently next time.

The biggest mistake was trusting the model on specific numerical
rules. I lost about ninety minutes chasing a wrong NI threshold
that I would have caught in five minutes by going to gov.uk first.
The rule for me now is that AI is fine for "how do I structure
this" but not for "what is the actual number". I caught it before
submission, but only because the prompt-2 critique flagged a
related bug and I started double-checking.

The second thing is testing. I tested the tax band logic well. I
did not test the CLI parsing. When I demoed the tool to my flatmate,
he hit a typo in the year flag that returned a confusing error. A
proper CLI test would have caught that. Next time, the CLI gets
the same coverage as the calculation.

The model helped most when I treated it as a critic, not as a
writer. Prompt 2 was the most useful exchange in the project. The
first prompt produced code I had to rewrite. The second produced
criticism I could act on.
