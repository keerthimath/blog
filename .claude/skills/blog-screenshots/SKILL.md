---
name: blog-screenshots
description: Make screenshots for a blog post of an app or dashboard without exposing real data — build a fictional demo dataset, render the real UI from it, and capture 2x PNGs with headless Chrome. Use when a post needs screenshots, UI images or "show what it looks like".
---

# Screenshots for a post, from fictional data

Posts on this blog are public. A screenshot of a real system leaks names, IDs, counts and findings even when the text is careful. So screenshots always come from the **real UI rendered over fictional data**: readers see the genuine feature, nothing real.

## 1. Build a demo dataset

Write a small script (keep it outside the blog repo, e.g. in a scratch folder) that produces the same files the app reads — JSON, CSV, a SQLite file, an API stub — filled with fictional content:

- Company and environments: **Contoso**, `contoso-retail-prod`, `rg-orders-qa`.
- Resources and people: `orders-api-prod`, `kv-shared-prod`, `jane.doe@contoso.example`.
- IDs: `00000000-0000-0000-0000-000000000000`, `11111111-…`, `adb-1111111111111111.11.azuredatabricks.net`.
- Make the data **exercise every feature you'll show**: a critical finding, something to review, an item that's filtered out, an empty state, a long name that wraps. Screenshots of a feature with nothing in it don't explain anything.

Then run the app's own generator or server against that data, pointing its config at the demo files (environment variables, a temp config file, or monkeypatching a path in a small driver script). Never edit the app's real config to do this.

If the page fetches from an API, replace the call in the rendered HTML with a stub before screenshotting, for example:

```python
html = html.replace("fetch('/api/items')", "Promise.resolve({json:()=>({items:[{name:'demo'}]})})")
```

## 2. Capture with `tools/screenshot.py`

```bash
python3 tools/screenshot.py demo/dashboard.html <slug>/overview.png --height 1000
python3 tools/screenshot.py demo/dashboard.html <slug>/detail.png --height 1300 \
  --css ".summary,.insights{display:none!important}" \
  --js "document.querySelector('.row').click()"
python3 tools/screenshot.py demo/dashboard.html <slug>/dark.png --height 1300 --theme dark
```

- Output is 2x: 2880px wide from a 1440px window, matching existing posts.
- **Hide, don't scroll.** To show something lower on the page, hide the parts above it with `--css`. Scrolling in headless Chrome leaves a blank band at the top of the image.
- Use `--js` to put the UI in an interesting state: click a filter, open a row, fold a group, type in a search box (`q.value='x'; q.dispatchEvent(new Event('input'))`). It runs 250 ms after load; chain steps with `setTimeout`.
- Pick `--height` so the image ends just after the content that matters.
- Headless Chrome won't go narrower than about 500px, so `--width 420` is really a cropped 500px page. Don't present it as a phone screenshot.
- Show one shot in the dark theme if the app has one; it tells readers the feature exists without a sentence about it.

## 3. Look at every image

Open each PNG and check:

- It shows the state you meant (the row is expanded, the filter is on, the right group is open).
- Nothing real slipped in: no real names, IDs, hostnames, emails, counts or org names anywhere, including small text, URLs and the page title.
- No layout bugs. If something looks wrong it may be a real bug in the app — fix it there, then retake.

Then get the size for the `<img>` tag: `sips -g pixelWidth -g pixelHeight <slug>/name.png`.

## 4. Keep it reproducible

Keep the demo builder and the list of screenshot commands with your notes (not in the public repo if they mention the real project's internals), so the images can be retaken when the UI changes.
