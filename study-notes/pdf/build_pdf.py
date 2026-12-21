#!/usr/bin/env python3
"""Generate notes.html (one page per day, dark) from content.py. Render with render_pdf.js."""
import html, re
from pathlib import Path
from content import DAYS, DSA_ROWS, DSA_CODE, DSA_PROCESS, DSA_BIGO

root = Path(__file__).parent
GRP_COLOR = {"Full-stack": "#7ea6ff", "Systems and ML": "#b595ff", "LLM and native": "#f0a24a",
             "Interview": "#55c995", "Reference": "#93a0b5"}

def m(s):
    """escape, then apply `code` and **bold**"""
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    return s

def code_block(c):
    return f'<pre>{html.escape(c, quote=False)}</pre>'

FIRST_DAY_PAGE = 2
KEY_FIRST_PAGE = FIRST_DAY_PAGE + len(DAYS) + 1          # after the DSA page
KEY_GROUPS = [(1, 6), (7, 12), (13, 17)]

def page_of_day(n): return FIRST_DAY_PAGE + n - 1
def key_page_of_day(n):
    for i, (a, b) in enumerate(KEY_GROUPS):
        if a <= n <= b: return KEY_FIRST_PAGE + i

def footer(num, label="Study notes"):
    return f'<div class="foot"><span>{label}</span><span>{num}</span></div>'

pages = []

# ---- cover
toc = []
for d in DAYS:
    toc.append(f'<li><span class="tn" style="color:{GRP_COLOR[d["grp"]]}">{d["n"]:02d}</span>'
               f'<span class="tt">{m(d["title"])}</span><span class="tp">{page_of_day(d["n"])}</span></li>')
toc.append(f'<li><span class="tn" style="color:{GRP_COLOR["Reference"]}">DS</span><span class="tt">Data structures and algorithms patterns</span><span class="tp">{FIRST_DAY_PAGE+len(DAYS)}</span></li>')
toc.append(f'<li><span class="tn" style="color:{GRP_COLOR["Reference"]}">A</span><span class="tt">Answer key</span><span class="tp">{KEY_FIRST_PAGE}</span></li>')
pages.append(f'''
<section class="page cover"><div class="inner">
  <p class="kicker">17 days · one page each</p>
  <h1 class="big">Study notes</h1>
  <p class="sub">Software, AI and forward deployed engineering</p>
  <div class="how">
    <b>How to use a page</b>
    <ol>
      <li>Read it once.</li>
      <li>Close it and say the answers out loud.</li>
      <li>Check yourself against the answer key at the back.</li>
      <li>Do the build by hand, with AI off.</li>
    </ol>
  </div>
  <ul class="toc">{''.join(toc)}</ul>
</div>{footer(1)}</section>''')

# ---- day pages
for d in DAYS:
    col = GRP_COLOR[d["grp"]]
    bullets = "".join(f"<li>{m(p)}</li>" for p in d["points"])
    qs = "".join(f'<li><span class="qn">{d["n"]}.{i+1}</span>{m(q)}</li>' for i, (q, a) in enumerate(d["qa"]))
    pages.append(f'''
<section class="page" style="--c:{col}"><div class="inner">
  <div class="top"><span class="dn">DAY {d["n"]}</span><span class="grp">{d["grp"]}</span></div>
  <h1>{m(d["title"])}</h1>
  <p class="why"><b>On your resume</b> {m(d["why"])}</p>
  <h2>Know this</h2>
  <ul class="pts">{bullets}</ul>
  {code_block(d["code"])}
  <h2>Be able to answer <small>answers on p. {key_page_of_day(d["n"])}</small></h2>
  <ul class="qs">{qs}</ul>
  <p class="build"><b>Build by hand</b> {m(d["build"])}</p>
</div>{footer(page_of_day(d["n"]))}</section>''')

# ---- DSA page
rows = "".join(f'<tr><td class="p">{m(a)}</td><td>{m(b)}</td><td>{m(c)}</td></tr>' for a, b, c in DSA_ROWS)
proc = "".join(f"<li>{m(p)}</li>" for p in DSA_PROCESS)
bigo = "".join(f'<span><b>{html.escape(a)}</b> {html.escape(b)}</span>' for a, b in DSA_BIGO)
pages.append(f'''
<section class="page" style="--c:{GRP_COLOR["Reference"]}"><div class="inner">
  <div class="top"><span class="dn">REFERENCE</span><span class="grp">Daily practice</span></div>
  <h1>Data structures and algorithms patterns</h1>
  <p class="why"><b>How to use</b> Name the pattern first, then code it. Two problems a day, by hand. Try for 30 minutes before reading a solution, then rewrite it from memory.</p>
  <h2>Pick the pattern</h2>
  <table class="dsa"><thead><tr><th>Pattern</th><th>Clue in the problem</th><th>Idea</th></tr></thead><tbody>{rows}</tbody></table>
  {code_block(DSA_CODE)}
  <h2>For every problem</h2>
  <ol class="proc">{proc}</ol>
  <div class="bigo">{bigo}</div>
</div>{footer(FIRST_DAY_PAGE+len(DAYS))}</section>''')

# ---- answer key pages
for gi, (a, b) in enumerate(KEY_GROUPS):
    blocks = []
    for d in DAYS:
        if a <= d["n"] <= b:
            items = "".join(
                f'<div class="ka"><span class="qn">{d["n"]}.{i+1}</span><div><p class="q">{m(q)}</p><p class="a">{m(ans)}</p></div></div>'
                for i, (q, ans) in enumerate(d["qa"]))
            blocks.append(f'<div class="kd" style="--c:{GRP_COLOR[d["grp"]]}"><h3><span>{d["n"]:02d}</span>{m(d["title"])}</h3>{items}</div>')
    pages.append(f'''
<section class="page key"><div class="inner">
  <div class="top"><span class="dn">ANSWER KEY</span><span class="grp">Days {a} to {b}</span></div>
  <div class="cols">{''.join(blocks)}</div>
</div>{footer(KEY_FIRST_PAGE+gi, "Study notes · Answer key")}</section>''')

css = (root / "style.css").read_text(encoding="utf-8")
doc = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Study notes</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;800&family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<style>{css}</style></head><body>{''.join(pages)}</body></html>'''
(root / "notes.html").write_text(doc, encoding="utf-8")
print(f"wrote notes.html: {len(pages)} pages")
