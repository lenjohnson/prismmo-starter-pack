# Marking notes: tax calculator example

Marker reading of the example submission in `README.md`. Comments
ordered by README section, then a final summary against the four
PRISM Framework&trade; lenses.

---

## Section by section

**Overview.** Clean. Names the variant, names the language, names
the scope. The choice of CLI is justified in one line, which is the
right level of detail for an Overview.

**Problem and requirements.** Strong. The Class 2 NI assumption is
a small piece of evidence that the student read the actual rules,
not just the brief. The personal allowance taper is named
explicitly. The "trust comes from the breakdown" line lifts directly
from the brief and is used to motivate a design choice later, which
is good signposting.

**User stories.** Adequate. Three stories, all directly traceable
to features in the build. No padding. No fourth story for the sake
of having a fourth.

**Design and planning.** Strong. Two decisions named in this
section: language choice (briefly justified) and dict vs JSON for
the rule data (more substantive). The rejection of the web variant
is named here, which is correct, and revisited in Development and
key decisions.

**Features.** Honest. The "Not built" subsection is the kind of
disclosure that builds marker trust. The Class 2 NI explanation
shows the student knows the rule, not just that they ran out of
time.

**AI-assisted development.** Strong. Three prompts. Each is named
with what was asked, what came back, what was kept, what was
changed. Prompt 3 is the most useful entry for the Decisions lens
because it includes a rejected output and the student's reasoning.
The specific catch on the AI's wrong NI thresholds is the kind of
detail a generic submission would not contain.

**Development and key decisions.** Acceptable, leaning strong.
Decisions 1 and 4 are well-justified. Decision 2 (functions vs
class) names the alternative considered. Decision 3 partly repeats
the Design section, which is fine but could have gone deeper.

**Testing.** Acceptable. Cases listed are appropriate. The
acknowledged gap on CLI testing is honest and shows up again in
the Reflection, which makes both sections stronger.

**Deployment.** Clear. Python version named. Two commands shown.
Marker can run this without further questions.

**Reflection.** Strong. Two specific lessons. The first ties to
prompt 3 (visible in the AI section). The second ties to the
testing gap (visible in the Testing section). The "model as critic,
not as writer" line is the kind of generalised insight that comes
from real reflection rather than template prose.

---

## Summary against the four lenses

| Lens          | Reading    | Why                                                                                                                           |
| ------------- | ---------- | ----------------------------------------------------------------------------------------------------------------------------- |
| Output        | Acceptable | Build runs. Tests cover the main calculation. CLI parsing is untested. The known Class 4 NI gap is honest but unaddressed.    |
| Process       | Strong     | Brief is read carefully. Design is concrete. AI section shows iteration. The student's voice runs through all three sections. |
| Decisions     | Strong     | Four named decisions. Each names the alternative considered. Prompt 3 is a clear rejected-AI-output example.                  |
| Understanding | Strong     | Reflection is specific and traceable. Each claim ties back to a piece of code, a prompt, or a decision earlier.               |

**Mapped to existing assessment criteria.** This submission is
likely a merit overall. The Output reading prevents a clean
distinction. The Process, Decisions, and Understanding readings
support a strong upper-merit position. Final grade depends on the
module's grading scheme.

---

## Feedback for the student

Two things to keep doing. Three to push further.

Keep doing:

- The honest "Not built" subsection in Features.
- The way the AI section traces specific changes back to specific
  prompts.

Push further:

- Test the CLI as carefully as you tested the calculation.
- Close the known Class 4 NI band edge gap before submission, not
  after.
- The rule about not trusting AI for specific numbers is a good
  generalisation. Write it down somewhere you will see it next
  project.

---

PrismMO.
