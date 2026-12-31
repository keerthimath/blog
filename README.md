# blog

Static site served via GitHub Pages at
**https://keerthimath.github.io/blog/**

Plain HTML, no build step (`.nojekyll` disables Jekyll processing).

> This repository is a cleaned copy of the private repo the posts were written in. Sample data in one post and the
> commit author email were replaced throughout the history; commit dates are unchanged.

## Posts

| date | post | path |
|---|---|---|
| 2026-12-31 | Every Resource Needs a Reason | [`every-resource-needs-a-reason/`](every-resource-needs-a-reason/) |
| 2026-10-17 | The Subscription You Actually Have | [`azure-resource-auditor/`](azure-resource-auditor/) |
| 2026-09-26 | Agent Proposes, DQX Disposes: Bringing It Home | [`agent-proposes-dqx-disposes-part-2/`](agent-proposes-dqx-disposes-part-2/) |
| 2026-09-04 | Unmasking the Connected Consumer | [`unmasking-the-connected-consumer/`](unmasking-the-connected-consumer/) |
| 2026-08-31 | Everything The Docs Don't Say Yet | [`dqx-studio-field-notes/`](dqx-studio-field-notes/) |
| 2026-08-31 | Agent Proposes, DQX Disposes | [`agent-proposes-dqx-disposes/`](agent-proposes-dqx-disposes/) |

## Adding a post

1. `mkdir <slug> && cp _template.html <slug>/index.html`, then fill in the placeholders.
2. Add a `<li>` to `index.html` and a row to the table above.
3. `git commit && git push` — Pages redeploys automatically. **The site is public.**

Two Claude Code skills in `.claude/skills/` cover the details:

- `write-blog-post` — structure, voice, components, figures, and a confidentiality checklist for writing up work projects.
- `blog-screenshots` — screenshots of the real UI over fictional demo data, captured at 2x with `tools/screenshot.py`.
