# [Project name]

> **Guidance.** One short line. What you built, in plain language.
> Imagine someone landing on this repo with no context. Replace this
> blockquote with your own sentence.

## Overview

> **Guidance.** Two or three sentences. What the project does, who
> it is for, and what shape it takes (web app, CLI, API, library).
> Anything beyond that belongs in later sections. Delete this
> blockquote when the section is filled in.

## Problem and requirements

> **Guidance.** Restate the brief in your own words. List the
> constraints. Name any assumptions you are making. The marker is
> reading this to see whether you understood the problem before you
> started building.

## User stories

> **Guidance.** Three to five user stories in standard format
> ("As a ..., I want ..., so that ..."). Pick the stories that
> drove your build, not every story you can think of.

## Design and planning

> **Guidance.** How you decided to approach the build. Architecture
> sketch in words. Tools and libraries chosen and why. Anything you
> rejected and the reason. Diagrams welcome but optional.

## Features

> **Guidance.** What the working build actually does. Bullet list is
> fine. If a planned feature is missing or partial, say so here in a
> short "Not built" subsection. Hiding gaps weakens the submission.

## AI-assisted development

> **Guidance.** This is the short, public-facing summary of your AI use.
> Pick the two or three prompts that meaningfully shaped the work. For each:
> what you asked, what came back, what you kept, what you changed, and why.
> Include at least one example of AI output you rejected. Quality of
> reflection beats volume of prompts. The fuller prompt history goes in
> [`AI-LOG.md`](AI-LOG.md), not here. Delete this blockquote when the
> section is filled in.

Full prompt-by-prompt record: [`AI-LOG.md`](AI-LOG.md).

- **Responsive gallery layout.** Asked for CSS to reflow the image cards to
  one column on small screens. The model used a 600px breakpoint; I moved it
  to 768px to match my wireframe and capped the container so the cards do not
  stretch on wide screens. Kept the grid approach, changed the breakpoint.
- **Navigation bar (rejected).** Asked for a navbar. The model returned a
  Bootstrap component built from `<div>` elements. I rejected it to avoid a
  heavy dependency and non-semantic markup, and wrote my own `<nav>` and
  `<ul>` that passes the W3C validator.

## Development and key decisions

> **Guidance.** Two to four decisions you made during the build,
> with the reasoning. Include rejected options where they show
> judgement. A marker reads this section for evidence that you, not
> the model, chose what shipped.

## Testing

> **Guidance.** What you tested, how, and what you found. Edge cases
> count. If something does not pass, say so and explain. Be honest
> about coverage. State what is not tested and why.

## Deployment

> **Guidance.** How to run it. Commands. Environment notes. Anyone
> reading this section should be able to clone the repo and get a
> working build without further questions.

## Reflection

> **Guidance.** Two short paragraphs. What you learned. What you
> would do differently. Tie at least one claim back to a decision,
> a prompt, or a piece of code earlier in this README. The marker
> is reading this for evidence that you can account for what you
> produced.

---

PrismMO. Making AI-assisted software development visible and assessable.
https://prismmo.com
