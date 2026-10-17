#!/usr/bin/env python3
"""
Take a 2x screenshot of a local HTML file for a blog post, with headless Chrome.

  python3 tools/screenshot.py page.html out.png --height 1300 \
      [--width 1440] [--theme dark] [--css ".summary{display:none!important}"] [--js "document.querySelector('.row').click()"]

- Output is 2x (2880px wide at the default 1440 width), matching existing posts.
- Hide what you don't want with --css instead of scrolling: headless scrolling
  leaves a blank band at the top of the image.
- --js runs 250 ms after load (click rows, open groups, type in search).
- Headless Chrome won't render narrower than ~500px; for phone shots use a real device.
Only ever point this at pages built from fictional demo data.
"""
import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

ap = argparse.ArgumentParser()
ap.add_argument('page'); ap.add_argument('out')
ap.add_argument('--width', type=int, default=1440); ap.add_argument('--height', type=int, default=1200)
ap.add_argument('--theme', choices=['light', 'dark']); ap.add_argument('--css', default=''); ap.add_argument('--js', default='')
a = ap.parse_args()

html = Path(a.page).read_text()
if a.theme:
    html = html.replace('<html lang="en">', f'<html lang="en" data-theme="{a.theme}">', 1)
inject = (f'<style>{a.css}</style><script>window.addEventListener("load",()=>setTimeout(()=>{{{a.js}}},250));</script></body>')
with tempfile.NamedTemporaryFile('w', suffix='.html', dir=Path(a.page).parent, delete=False) as f:
    f.write(html.replace('</body>', inject, 1))
    tmp = Path(f.name)
try:
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2',
                    f'--window-size={a.width},{a.height}', '--virtual-time-budget=4000',
                    f'--screenshot={Path(a.out).resolve()}', f'file://{tmp.resolve()}'], capture_output=True, check=False)
finally:
    tmp.unlink(missing_ok=True)
if not Path(a.out).exists():
    sys.exit('No screenshot written; is Google Chrome installed?')
print(a.out)
