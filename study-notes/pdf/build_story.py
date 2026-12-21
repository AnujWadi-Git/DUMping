#!/usr/bin/env python3
"""Generate story.html (beginner story version, dark, one page per day)."""
import html, re
from pathlib import Path
from stories_lite import STORIES, CAST

root = Path(__file__).parent
GRP = {"Full-stack": "#7ea6ff", "Systems and ML": "#b595ff", "LLM and native": "#f0a24a", "Interview": "#55c995"}

def m(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    return s

def footer(n): return f'<div class="foot"><span>Build it. Break it. Explain it.</span><span>{n}</span></div>'


def item_html(it):
    if isinstance(it, list):
        return '<div class="fg">' + "".join(item_html(x) for x in it) + '</div>'
    t, _, sub = it.partition("|")
    return f'<div class="fi"><b>{m(t)}</b>' + (f'<span>{m(sub)}</span>' if sub else '') + '</div>'

def diagram_html(rows):
    out = []
    for r in rows:
        kind = r[0]
        if kind == "flow":
            parts = []
            for i, it in enumerate(r[1]):
                if i: parts.append('<span class="fa">→</span>')
                parts.append(item_html(it))
            cap = f'<p class="cap">{m(r[2])}</p>' if len(r) > 2 and r[2] else ""
            out.append(f'<div class="fl">{"".join(parts)}</div>{cap}')
        elif kind == "compare":
            def side(t, cls):
                lines = "".join(f"<span>{m(x)}</span>" for x in t[1:])
                return f'<div class="cside {cls}"><b>{m(t[0])}</b>{lines}</div>'
            out.append(f'<div class="cmp">{side(r[1], "bad")}{side(r[2], "good")}</div>')
        elif kind == "tables":
            tbs = []
            for i, t in enumerate(r[1]):
                if i: tbs.append('<span class="fa">→</span>')
                head = "".join(f"<th>{m(c)}</th>" for c in t["cols"])
                body = ""
                for ri, row in enumerate(t["rows"]):
                    cls = ' class="mk"' if t.get("mark") == ri else ""
                    body += f'<tr{cls}>' + "".join(f"<td>{m(c)}</td>" for c in row) + "</tr>"
                tbs.append(f'<div class="tb"><b>{m(t["title"])}</b><table><tr>{head}</tr>{body}</table></div>')
            cap = f'<p class="cap">{m(r[2])}</p>' if len(r) > 2 and r[2] else ""
            out.append(f'<div class="tbs">{"".join(tbs)}</div>{cap}')
        elif kind == "bars":
            seq = "".join('<i class="seg">3 s</i>' for _ in range(5))
            par = "".join('<i class="seg par">3 s</i>' for _ in range(5))
            out.append(f'''<div class="bars">
  <div class="brow"><span class="bl">One after another</span><div class="bt">{seq}</div><span class="bv">15 s</span></div>
  <div class="brow"><span class="bl">At the same time</span><div class="bt stack">{par}</div><span class="bv">about 3 s</span></div></div>''')
        elif kind == "cards":
            cs = "".join(f'<div class="cd"><em>{m(a)}</em><b>{m(b)}</b><span>{m(c)}</span></div>' for a, b, c in r[1])
            out.append(f'<div class="cards4">{cs}</div>')
    return '<div class="diag">' + "".join(out) + '</div>'

pages = []

toc = "".join(
    f'<li><span class="tn" style="color:{GRP[s["grp"]]}">{s["n"]:02d}</span><span class="tt">{m(s["title"])}{" <i>side quest</i>" if s["kind"]=="Side quest" else ""}</span><span class="tp">{s["n"]+2}</span></li>'
    for s in STORIES)
cast = "".join(f'<div class="cs"><b>{m(a)}</b><span>{m(b)}</span></div>' for a, b in CAST)
pages.append(f'''
<section class="page cover"><div class="inner">
  <p class="kicker">A story in 17 chapters · no experience needed</p>
  <h1 class="big">Build it.<br>Break it.<br>Explain it.</h1>
  <p class="sub">Everything on your resumes, taught through one story about a blood bank, a blunt coordinator, and a rubber duck.</p>
  <h2 class="ch">The cast</h2>
  <div class="cast">{cast}</div>
  <h2 class="ch">The chapters</h2>
  <ul class="toc">{toc}</ul>
</div>{footer(1)}</section>''')

def box(cls, title, body, sub=""):
    return f'<div class="mb {cls}"><b>{title}</b><span>{body}</span><i>{sub}</i></div>'

pages.append(f'''
<section class="page map"><div class="inner">
  <div class="top"><span class="dn">THE QUEST MAP</span><span class="grp">Read this once</span></div>
  <h1>How all the pieces fit</h1>
  <p class="lede">Your main quest is a blood bank app. Here is the whole thing on one page. Every chapter in this story is one box. The side quests are your other projects.</p>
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
    paras = ""
    for para in s["story"]:
        if para.startswith("§H "):
            paras += f'<p class="hook">{m(para[3:])}</p>'
        else:
            # a duck line may sit at the end of a paragraph: split it out
            if "§D " in para:
                before, duck = para.split("§D ", 1)
                if before.strip():
                    paras += f"<p>{m(before.strip())}</p>"
                paras += f'<p class="duck">{m(duck.strip())}</p>'
            else:
                paras += f"<p>{m(para)}</p>"
    words = "".join(f'<div class="w"><b>{m(t)}</b><span>{m(d)}</span></div>' for t, d in s["words"])
    label = "SIDE QUEST" if s["kind"] == "Side quest" else ("FINAL CHAPTER" if s["kind"] == "Final chapter" else f'CHAPTER {s["n"]}')
    pages.append(f'''
<section class="page story lite" style="--c:{col}"><div class="inner">
  <div class="top"><span class="dn">{label}</span><span class="grp">{s["tag"]}</span></div>
  <h1>{m(s["title"])}</h1>
  <div class="text">{paras}</div>
  {diagram_html(s["diagram"])}
  <div class="one"><b>The idea in one line</b>{m(s["one"])}</div>
  <div class="words">{words}</div>
  <p class="build"><b>Try it</b> {m(s["try_"])}</p>
</div>{footer(s["n"] + 2)}</section>''')

css = (root / "style.css").read_text(encoding="utf-8") + (root / "story.css").read_text(encoding="utf-8") + (root / "lite.css").read_text(encoding="utf-8")
doc = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Build it. Break it. Explain it.</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;800&family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<style>{css}</style></head><body>{''.join(pages)}</body></html>'''
(root / "story.html").write_text(doc, encoding="utf-8")
print(f"wrote story.html: {len(pages)} pages")
