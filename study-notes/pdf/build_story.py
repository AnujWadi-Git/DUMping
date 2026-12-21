#!/usr/bin/env python3
"""Generate story.html (beginner story version, dark, one page per day)."""
import html, re
from pathlib import Path
from stories import STORIES

root = Path(__file__).parent
GRP = {"Full-stack": "#7ea6ff", "Systems and ML": "#b595ff", "LLM and native": "#f0a24a", "Interview": "#55c995"}

def m(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    return s

def footer(n): return f'<div class="foot"><span>Study notes · the story version</span><span>{n}</span></div>'

pages = []

toc = "".join(
    f'<li><span class="tn" style="color:{GRP[s["grp"]]}">{s["n"]:02d}</span><span class="tt">{m(s["title"])}</span><span class="tp">{s["n"]+2}</span></li>'
    for s in STORIES)
pages.append(f'''
<section class="page cover"><div class="inner">
  <p class="kicker">Start here · no experience needed</p>
  <h1 class="big">Study notes,<br>as stories</h1>
  <p class="sub">Every idea from your resumes, explained like a friend would. One short story a day.</p>
  <div class="how"><b>How to read a page</b><ol>
    <li>Read the story once, slowly. Skip nothing.</li>
    <li>Learn the new words at the bottom, they are only a few.</li>
    <li>Say the one-line summary out loud.</li>
    <li>Do the small "try it" with AI turned off.</li></ol></div>
  <ul class="toc">{toc}</ul>
</div>{footer(1)}</section>''')

def box(cls, title, body, sub=""):
    return f'<div class="mb {cls}"><b>{title}</b><span>{body}</span><i>{sub}</i></div>'

pages.append(f'''
<section class="page map"><div class="inner">
  <div class="top"><span class="dn">THE MAP</span><span class="grp">Read this once</span></div>
  <h1>How all the pieces fit</h1>
  <p class="lede">You are building a blood bank app. Here is the whole thing on one page. Every day in this PDF is one box.</p>
  <div class="flow">
    {box("c1","The screen","Phone app or website","React, Capacitor · Days 2–3")}
    <span class="ar">⇄</span>
    {box("c1","The conversation","Requests and responses over the internet","HTTP · Day 1")}
    <span class="ar">⇄</span>
    {box("c1","The kitchen","A server that answers","Express, FastAPI · Days 4, 7")}
    <span class="ar">⇄</span>
    {box("c1","The filing cabinet","Data stored safely","SQL, Postgres, Supabase · Days 5–6")}
  </div>
  <div class="branch"><span class="ar down">↓</span><span class="ar down">↓</span></div>
  <div class="two">
    {box("c2","Models you train","Learn from past data","Forecasting, LSTM, BERT · Days 9–11")}
    {box("c3","AI you call","Reads, looks things up, acts","LLM, RAG, MCP, agents · Days 12–14")}
  </div>
  <div class="band c1">Around everything: <b>Git</b> saves your work (Day 1) · <b>CI/CD and AWS</b> test, ship and host it (Day 7) · <b>Scaling and queues</b> keep it fast (Day 8)</div>
  <div class="band c3">On your own Mac: <b>Swift clipboard app, on-device AI, graphics translation</b> (Day 15)</div>
  <div class="band c4">How you talk about it: <b>working with AI helpers, leading people, STAR stories, the mock interview</b> (Days 16–17)</div>
</div>{footer(2)}</section>''')

for s in STORIES:
    col = GRP[s["grp"]]
    paras = "".join(f"<p>{m(p)}</p>" for p in s["story"])
    words = "".join(f'<div class="w"><b>{m(t)}</b><span>{m(d)}</span></div>' for t, d in s["words"])
    pages.append(f'''
<section class="page story" style="--c:{col}"><div class="inner">
  <div class="top"><span class="dn">DAY {s["n"]}</span><span class="grp">{s["grp"]}</span></div>
  <h1>{m(s["title"])}</h1>
  <p class="tag">{m(s["tag"])}</p>
  <div class="text">{paras}</div>
  <div class="one"><b>In one line</b>{m(s["one"])}</div>
  <h2>New words</h2>
  <div class="words">{words}</div>
  <p class="build"><b>Try it by hand</b> {m(s["try_"])}</p>
</div>{footer(s["n"] + 2)}</section>''')

css = (root / "style.css").read_text(encoding="utf-8") + (root / "story.css").read_text(encoding="utf-8")
doc = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Study notes as stories</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;800&family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<style>{css}</style></head><body>{''.join(pages)}</body></html>'''
(root / "story.html").write_text(doc, encoding="utf-8")
print(f"wrote story.html: {len(pages)} pages")
