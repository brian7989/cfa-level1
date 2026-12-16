"""Idempotently add the top 'Mark done' pill to lesson pages (and strip the old end-of-page block).
Usage: python3 tools/add_done.py file.html ...
State API: localStorage key 'cfa-done:<filename>' = '1' when done; window.cfaDone = {key, get(), set(bool)}; set() fires a 'cfa-done-change' event on document."""
import sys, re
CSS = '<style>.done{display:flex;justify-content:flex-end;align-items:center;gap:6px;margin:0 0 6px;padding:0;border:0;background:none;color:var(--mute,#6b6a64);font:500 13px "Pretendard Variable",Pretendard,sans-serif;cursor:pointer;user-select:none;opacity:.8;transition:color .15s,opacity .15s}.done:hover{opacity:1;color:var(--clayd,#b85c3e)}.done input{position:absolute;opacity:0;pointer-events:none}.done .ic{width:14px;height:14px;border:1.5px solid currentColor;border-radius:50%;display:inline-grid;place-content:center;font-size:9px;line-height:1}.done .on{display:none}.done:has(input:checked){color:var(--clayd,#b85c3e);opacity:1}.done:has(input:checked) .ic{color:#fff;background:#d97757;border-color:#d97757}.done:has(input:checked) .ic::after{content:"\\2713"}.done:has(input:checked) .off{display:none}.done:has(input:checked) .on{display:inline}.done:has(input:focus-visible) .ic{outline:2px solid #d97757;outline-offset:2px}.over{text-wrap:balance}</style>\n'
LABEL = '<label class="done" title="Saved in this browser only"><input type="checkbox" id="mark-done"><span class="ic"></span><span class="off">Mark done</span><span class="on">Done</span></label>\n'
JS = '<script>window.cfaDone=(function(){var k="cfa-done:"+location.pathname.split("/").pop(),c=document.getElementById("mark-done");function get(){try{return localStorage.getItem(k)==="1"}catch(e){return false}}function set(v){try{v?localStorage.setItem(k,"1"):localStorage.removeItem(k)}catch(e){}c.checked=v;document.dispatchEvent(new CustomEvent("cfa-done-change",{detail:{key:k,done:v}}))}c.checked=get();c.onchange=function(){set(c.checked)};return{key:k,get:get,set:set}})()</script>\n'
for f in sys.argv[1:]:
    s = open(f).read()
    s = re.sub(r'<style>\.done\{.*?</style>\n<label class="done">.*?</label>\n', '', s, flags=re.S)
    s = re.sub(r'<script>\{var k="cfa-done:.*?</script>\n|<script>window\.cfaDone=.*?</script>\n', '', s, flags=re.S)
    s = re.sub(r'<style>\.done\{.*?</style>\n<label class="done".*?</label>\n', '', s, flags=re.S)
    s = re.sub(r'<style>\.done\{float.*?</style>\n<label class="done" title.*?</label>\n', '', s, flags=re.S)
    assert s.count("<article>") == 1 and s.count("</body>") == 1, f
    s = s.replace("<article>\n", "<article>\n" + CSS + LABEL, 1).replace("</body>", JS + "</body>")
    open(f, "w").write(s)
