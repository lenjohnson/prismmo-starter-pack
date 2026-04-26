# Assignment: small business tax calculator

A two to three week programming assignment for HND Level 4 or Level
5 students. Adaptable up to degree level. Suitable for any language
or framework. Variants noted at the end.

## The problem

A small business owner wants a tool that estimates their annual tax
liability based on:

- Gross annual income
- Allowable expenses
- Pension contributions
- Tax year (the tool should support at least the current and the
  previous UK tax year)

The calculator must:

- Apply the correct income tax bands and rates for the chosen year.
- Apply the personal allowance taper for income above the threshold.
- Calculate Class 4 National Insurance for self-employed users.
- Show a breakdown of how the figure was reached, not just the
  total.

The user needs to trust the figure. Trust comes from the breakdown,
not from the number alone.

## What to submit

- A working build the marker can run.
- A repo with the README structure given in
  `assignment/student-readme-template.md`.
- The "AI-assisted development" section completed honestly, per
  `assignment/ai-use-expectations.md`.

## Constraints

- Use a language and framework appropriate to the unit you are on.
- Do not pull a tax library off the shelf. The point is to model
  the rules yourself.
- Tests are required for the band calculation and for the personal
  allowance taper. Other tests welcome.
- Code style follows the conventions of your chosen language. Code
  must run on a clean clone.

## Suggested timeline

| Week | Focus                                                      |
| ---- | ---------------------------------------------------------- |
| 1    | Read the brief, restate it, sketch the design, set up repo |
| 2    | Build the core calculation. Write tests for the bands      |
| 3    | Add the breakdown, polish the README, write the reflection |

## How this is marked

Marked under the four PRISM Framework&trade; lenses: Output, Process,
Decisions, Understanding. The README carries most of the evidence
for Process, Decisions, and Understanding. The build and tests
carry the evidence for Output. The marking checklist is in
`marking/checklist.md`. The annotated example in
`marking/annotated-example/` shows what the lenses look like in
practice.

Existing module assessment criteria still apply. The lenses sit on
top of those criteria. They do not replace them.

## Variants

Pick one variant. State which one in the README's Overview.

**Web variant.** Build a small web UI for the calculator. Same
calculation rules, same submission format. Marker can run it
locally.

**API variant.** Expose the calculator as a JSON API with two or
three endpoints. Same rules, plus a simple integration test.

**CLI variant.** Build a command line tool. Faster to test, less UI
work, focuses the marking on the calculation logic.

## Sources for the tax rules

You are responsible for using the correct rates. The official source
is gov.uk. Do not rely on AI-generated rule data without checking.

- https://www.gov.uk/income-tax-rates
- https://www.gov.uk/self-employed-national-insurance-rates

If you find a discrepancy in the brief itself, raise it with the
unit lead. Do not silently work around it.

---
