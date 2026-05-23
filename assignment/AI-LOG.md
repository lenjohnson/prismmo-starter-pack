# AI-Assisted Development Log

This file is the fuller record of how I used AI on this project. The README carries a short summary of the two or three exchanges that shaped the build. This log holds the rest, in the order they happened, so the README stays readable while the full trail is one click away.

Attribution for any AI-generated code lives in the README under Credits, not here. This file is about the thinking: what I asked, what came back, and what I decided.

**Privacy:** I do not paste personal or sensitive data into AI tools, and I do not record any in this log. If a prompt would contain private data, I reword it before saving it here.

## How to read this log

Each entry below is one meaningful exchange with an AI tool. The part that matters is what I kept, changed, or rejected, because that is where my decision shows. Tool and date are noted so the trail can be followed.

## Entries

### 1. Responsive layout for the gallery section

- **Date:** 2026-05-12
- **Tool:** [name of AI tool]
- **Where in the project:** Features, gallery grid (`assets/css/style.css`)
- **Prompt:** "Give me CSS so a row of image cards reflows to one column on small screens."
- **What it returned:** a CSS Grid layout with a single breakpoint at 600px.
- **What I checked:** the breakpoint did not match my design, which switches at 768px, and the cards stretched on very wide screens.
- **What I kept:** the `grid-template-columns` approach using `auto-fit` and `minmax`.
- **What I changed and why:** moved the breakpoint to 768px to match my wireframe, and added a `max-width` on the container so the cards do not stretch on large monitors.
- **Where it ended up:** commit "Add responsive gallery grid".

### 2. Navigation bar (rejected)

- **Date:** 2026-05-13
- **Tool:** [name of AI tool]
- **Where in the project:** site header
- **Prompt:** "Write me a navbar for my site."
- **What it returned:** a Bootstrap navbar that pulled in the full Bootstrap stylesheet and used `<div>` elements for the menu.
- **Why I rejected it:** the unit rewards semantic markup and HTML that passes the W3C validator, and I did not want a heavy dependency for one component. The `<div>`-based menu was not semantic.
- **What I did instead:** wrote the navigation myself using a `<nav>` element and a `<ul>` list, styled with my own CSS. It passes the validator and matches the rest of the site.
- **Where it ended up:** commit "Add semantic site navigation".

## Template for a new entry

Copy this block for each meaningful exchange. Keep it to a few lines. Quality of reflection beats a long list.

### N. [short title]

- **Date:** [YYYY-MM-DD]
- **Tool:** [name of AI tool]
- **Where in the project:** [section, file, or feature]
- **Prompt:** [what you asked]
- **What it returned:** [short summary, not the full transcript]
- **What I checked / what was wrong:** [the errors or gaps you found]
- **What I kept:** [what you carried into the build]
- **What I changed and why:** [your decision and the reason]
- **Where it ended up:** [file, function, or commit]

## Appendix: full transcripts (optional)

Leave this empty unless a tutor asks for the full back-and-forth of a specific exchange. If they do, paste it here under a clear heading, and keep the entries above short so the log stays readable.
