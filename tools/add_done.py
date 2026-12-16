"""Idempotently add the 'Mark done' checkbox to lesson pages. Usage: python3 tools/add_done.py file.html ..."""
import sys
CSS = '<style>.done{display:flex;align-items:center;gap:10px;margin:40px 0 0;padding:14px 18px;background:var(--card,#fff);border:1px solid var(--line,#e8e6dc);border-radius:14px;font:600 16px "Pretendard Variable",Pretendard,sans-serif;cursor:pointer}.done input{width:20px;height:20px;accent-color:#d97757;margin:0}.done small{margin-left:auto;font-weight:400;font-size:13px;color:var(--mute,#6b6a64)}</style>\n'
LABEL = '<label class="done"><input type="checkbox" id="mark-done"> Mark done<small>Saved in this browser only</small></label>\n'
JS = '<script>{var k="cfa-done:"+location.pathname.split("/").pop(),c=document.getElementById("mark-done");try{c.checked=localStorage.getItem(k)==="1";c.onchange=function(){c.checked?localStorage.setItem(k,"1"):localStorage.removeItem(k)}}catch(e){}}</script>\n'
for f in sys.argv[1:]:
    s = open(f).read()
    if 'id="mark-done"' in s: continue
    assert s.count("</article>") == 1 and s.count("</body>") == 1, f
    s = s.replace("</article>", CSS + LABEL + "</article>").replace("</body>", JS + "</body>")
    open(f, "w").write(s)
