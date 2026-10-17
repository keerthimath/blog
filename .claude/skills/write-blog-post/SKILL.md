---
name: write-blog-post
description: Write a new post for this blog (keerthimath.github.io/blog) about something built at work — a tool, pipeline, app or pattern — as a plain-HTML page in the house style, with diagrams and screenshots, then add it to index.html and README.md. Use when asked to write, draft or add a blog post, article or write-up for this repo.
---

# Writing a post for this blog

The site is **public** (GitHub Pages). Everything in a post can be read by anyone, forever. Work projects are written up as patterns and lessons, never as a description of the employer's real environment.

## 1. Gather the story before writing

Read the project you're writing about (code, README, commit history, the conversation). Pull out:

- **The problem** a reader would recognise in their own work.
- **What was built**, in one paragraph.
- **4–6 decisions or techniques** worth a section each — the interesting *why*, not a feature list.
- **What went wrong or surprised you.** The lessons section is often the most useful part.
- **One or two small code snippets** that carry an idea (a rule, a function, a config), not boilerplate.

## 2. Confidentiality checklist (do this before and after writing)

Never put any of these in a post, its images, its alt text or its commit message:

- Employer, client or team names; internal product names that aren't public.
- Subscription, tenant, account, workspace, org or object IDs; real hostnames or URLs.
- Real resource, table, catalog, job, endpoint or person names; email addresses.
- Real counts, findings or incidents ("3 production catalogs reachable from QA"). Describe the *kind* of finding instead.
- Screenshots of real systems. Use fictional demo data (see the `blog-screenshots` skill).

Use clearly fictional stand-ins: **Contoso**, `orders-api-prod`, `jane.doe@contoso.example`, `00000000-0000-0000-0000-000000000000`. Public, documented constants (e.g. a vendor's well-known app ID) are fine.

Before committing, scan the new files for the real names from the source project and for GUIDs:

```bash
grep -rniE "<real-company>|<real-subscription>|<real-workspace>|@<real-domain>" <slug>/ index.html README.md
grep -rnoE "[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}" <slug>/
```

## 3. Structure

Start from `_template.html` (copy it to `<slug>/index.html`). It carries the shared styles, the dark theme, the sticky section rail and the reveal-on-scroll script. Keep the CSS as is so posts stay consistent; add rules only for new components.

The page has these parts, in this order:

| Part | Markup | Guidance |
|---|---|---|
| Kicker | `<p class="kicker">Topic · subtopic</p>` | Two short topic labels. |
| Title | `<h1>Plain start <em>emphasised end</em></h1>` | A phrase with a point of view, 3–6 words. Not "Building X with Y". |
| Standfirst | `<p class="standfirst">` | 2–3 sentences: the problem, what was built, why it matters. |
| Byline | `<p class="byline">` | Name, Medium link, `~N min read` (about 230 words a minute). |
| Rail | `<nav class="rail">` with `<li data-stage="id">` | One item per numbered section; ids match the sections. |
| Lede | `<section class="lede">` | Two paragraphs, then usually Figure 1: an overview diagram. |
| Sections | `<section data-stage="id">` + `<h2><span class="h2-num">01</span>…</h2>` | 4–6 sections, each one idea. `h3` for sub-points. |
| Close | `<p class="kicker-close">` | One line, ideally three short clauses. |
| Footer | `<footer>` | What it's built with, linked; copyright line. |

Components to reach for:

- `.principle` — one memorable sentence, pulled out with a small label.
- `.note` with `.note-label` — the takeaway of a section.
- `.code` with `.code-head` — short snippets. Colour with `<span class="k">` (keywords), `.s` (strings/values), `.c` (comments). Escape `<`, `>` and `&`.
- `.tablewrap > table` with `.pill.pass / .hold / .drop / .wait` — rules, checks, comparisons.
- `.chips > .chip` — small sets of named things.
- Inline SVG diagrams in `.figframe` — draw with `var(--ink)`, `var(--rule)`, `var(--accent)` etc. so they work in both themes; set `font-family="var(--font-mono)"`; give each a `<title>` and `aria-labelledby`.
- Screenshots in `.figframe.shot` (see below).

## 4. Voice

Match the existing posts:

- First person plural ("we built", "we learned"), past tense for the story, present tense for how it works.
- Concrete over abstract: name the actual check, setting, API or rule.
- Short paragraphs (2–4 sentences). Bold the one phrase per paragraph a skimmer should catch.
- Explain trade-offs honestly; a "what we learned" or "what the docs don't say" section is expected.
- Typographic entities: `&rsquo;` `&ldquo;` `&rdquo;` `&mdash;` `&middot;` `&rarr;`.
- No marketing tone, no "In this blog post we will…", no emoji.

## 5. Figures

Every post should be readable from its figures alone. Aim for one figure per section.

- **Diagrams** (inline SVG) for architecture, data flow and relationships.
- **Screenshots** for anything with a UI. Make them with the `blog-screenshots` skill from fictional data, save them next to the post as PNG, and embed:

```html
<figure class="reveal">
  <div class="figframe shot"><img src="name.png" alt="What the screenshot shows, specifically" width="2880" height="2400" loading="lazy"></div>
  <figcaption><b>Figure N.</b> What to notice in it.</figcaption>
</figure>
```

- Set `width`/`height` to the PNG's real pixel size (`sips -g pixelWidth -g pixelHeight name.png`) so the page doesn't jump while loading.
- Alt text describes the content; the caption says what to notice. Don't repeat one in the other.
- Number figures in reading order and check them: `grep -o 'Figure [0-9]*\.' <slug>/index.html`.

## 6. Add it to the site

1. **`index.html`** — add a new `<li>` at the top of `<ul class="posts">`:
   ```html
   <li>
     <div class="meta">YYYY-MM-DD &middot; Topic</div>
     <a class="title" href="./<slug>/">Title</a>
     <p class="blurb">One or two sentences. <a href="./<slug>/">Read &rarr;</a></p>
   </li>
   ```
2. **`README.md`** — add a row at the top of the Posts table.

## 7. Check before committing

- Open `<slug>/index.html` in a browser, light and dark. Check every figure renders and the rail highlights as you scroll.
- Screenshot the top of the post once with `tools/screenshot.py` and look at it.
- Run the confidentiality scan from step 2.
- Commit with `Add post: <Title>`. **Pushing publishes the post publicly** — confirm with the author before `git push`.
