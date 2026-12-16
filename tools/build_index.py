"""Rebuild index.html from lessons.json. Run from the repo root: python3 tools/build_index.py"""
import json, html
d = json.load(open("lessons.json"))
by = {}
for l in d["lessons"]:
    by.setdefault(l["topic"], []).append(l)
days = [l for l in d["lessons"] if l.get("day")]
latest = max(days, key=lambda l: l["day"]) if days else None
total = sum(t["modules"] for t in d["topics"])
done_mods = {l["module"] for l in d["lessons"]}
e = html.escape

def row(l):
    tag = f'Day {l["day"]}' if l.get("day") else ("Lesson 1" if l.get("seed") else "Sample")
    return (f'<li><a href="{e(l["path"])}"><span class="ck"></span><span class="d">{tag}</span>'
            f'<span class="t">{e(l["title"])}</span>'
            f'<span class="m">{e(l["module"])} · {l.get("minutes", 25)} min · {e(l["date"])}</span></a></li>')

sections = []
for t in d["topics"]:
    ls = sorted(by.get(t["code"], []), key=lambda l: (l.get("day") is None, l.get("day") or 0, l["date"]))
    body = "<ul>" + "".join(row(l) for l in ls) + "</ul>" if ls else '<p class="empty">Not started</p>'
    sections.append(f'<section><h2><span class="n">{t["n"]:02d}</span>{e(t["name"])}'
                    f'<span class="c">{len({l["module"] for l in ls})}/{t["modules"]} modules</span></h2>{body}</section>')

hero = ""
if latest:
    hero = (f'<a class="today" href="{e(latest["path"])}"><span class="k">Latest · Day {latest["day"]}</span>'
            f'<span class="h">{e(latest["title"])}</span><span class="m">{e(latest["module"])} · {latest.get("minutes",25)} min</span></a>')

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>CFA Level I · Daily lessons</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.css">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#faf9f5,#262624);--card:light-dark(#fff,#30302e);--sunk:light-dark(#f0eee6,#1f1e1d);--ink:light-dark(#141413,#f5f4ee);--mute:light-dark(#6b6a64,#a6a39b);--line:light-dark(#e8e6dc,#3d3d3a);--clay:#d97757;--clayd:light-dark(#b85c3e,#e8957a)}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 "Pretendard Variable",Pretendard,-apple-system,system-ui,sans-serif;letter-spacing:-.01em}}
main{{max-width:760px;margin:0 auto;padding:clamp(32px,6vw,72px) max(5vw,18px) 96px}}
.over{{font-size:14px;color:var(--mute);margin:0 0 10px}}h1{{font-size:clamp(32px,5.6vw,44px);line-height:1.15;margin:0 0 14px;letter-spacing:-.025em}}
.lead{{color:var(--mute);margin:0 0 28px}}
.bar{{height:8px;background:var(--sunk);border-radius:99px;overflow:hidden;margin:0 0 6px}}.bar i{{display:block;height:100%;background:var(--clay)}}
.stat{{font-size:14px;color:var(--mute);margin:0 0 32px}}
.today{{display:block;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px 24px;text-decoration:none;color:inherit;margin:0 0 40px}}
.today:hover{{border-color:var(--clay)}}.today span{{display:block}}.today .k{{font-size:13px;font-weight:600;color:var(--clayd)}}.today .h{{font-size:22px;font-weight:700;margin:4px 0}}.today .m{{font-size:14px;color:var(--mute)}}
section{{border-top:1px solid var(--line);padding:18px 0}}
h2{{display:flex;align-items:baseline;gap:12px;font-size:19px;margin:0 0 6px}}h2 .n{{font-size:13px;color:var(--mute);font-variant-numeric:tabular-nums}}h2 .c{{margin-left:auto;font-size:13px;font-weight:500;color:var(--mute)}}
ul{{list-style:none;margin:6px 0 0;padding:0}}li a{{display:grid;grid-template-columns:20px 72px 1fr;gap:2px 12px;padding:10px 12px;border-radius:10px;text-decoration:none;color:inherit}}li a:hover{{background:var(--sunk)}}
.ck{{grid-row:span 2;width:16px;height:16px;margin-top:5px;border:1.5px solid var(--line);border-radius:50%}}li a.done .ck{{background:var(--clay);border-color:var(--clay);box-shadow:inset 0 0 0 3px var(--card)}}
.d{{font-size:13px;font-weight:600;color:var(--clayd);grid-row:span 2;padding-top:3px}}.t{{font-weight:600}}.m{{font-size:13px;color:var(--mute)}}
.empty{{font-size:14px;color:var(--mute);margin:0 0 0 37px}}
</style></head><body><main>
<p class="over">{e(d["exam"])} · one lesson a day, in curriculum order</p>
<h1>Daily lessons</h1>
<p class="lead">15–30 minute chapters: small concepts, worked examples, visuals and an end-of-lesson quiz.</p>
<div class="bar"><i style="width:{100*len(done_mods)/total:.1f}%"></i></div>
<p class="stat">{len(d["lessons"])} lessons · {len(done_mods)} of {total} modules started</p>
{hero}
{''.join(sections)}
</main>
<script>document.querySelectorAll("li a").forEach(function(a){{try{{if(localStorage.getItem("cfa-done:"+a.getAttribute("href").split("/").pop())==="1")a.classList.add("done")}}catch(e){{}}}})</script>
</body></html>
"""
open("index.html", "w").write(page)
print("index.html:", len(d["lessons"]), "lessons")
