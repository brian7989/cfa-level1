"""Idempotently add the top 'Mark done' pill to lesson pages (and strip the old end-of-page block).
Usage: python3 tools/add_done.py file.html ...
State API: localStorage key 'cfa-done:<filename>' = '1' when done; window.cfaDone = {key, get(), set(bool)}; set() fires a 'cfa-done-change' event on document."""
import sys, re
CSS = '<style>.done{float:right;display:inline-flex;align-items:center;gap:7px;margin:2px 0 0 12px;padding:5px 12px 5px 9px;border:1px solid var(--line,#e8e6dc);border-radius:999px;background:transparent;color:var(--mute,#6b6a64);font:500 13px "Pretendard Variable",Pretendard,sans-serif;cursor:pointer;user-select:none;transition:background .15s,color .15s,border-color .15s}.done:hover{border-color:#d97757}.done input{appearance:none;-webkit-appearance:none;width:15px;height:15px;margin:0;border:1.5px solid currentColor;border-radius:50%;display:grid;place-content:center;cursor:pointer}.done input:checked{background:#d97757;border-color:#d97757}.done input:checked::after{content:"";width:4px;height:7px;border:solid #fff;border-width:0 1.8px 1.8px 0;transform:rotate(45deg) translate(-1px,-1px)}.done:has(input:checked){color:var(--clayd,#b85c3e);border-color:#d97757}</style>\n'
LABEL = '<label class="done" title="Saved in this browser only"><input type="checkbox" id="mark-done"><span>Mark done</span></label>\n'
JS = '<script>window.cfaDone=(function(){var k="cfa-done:"+location.pathname.split("/").pop(),c=document.getElementById("mark-done");function get(){try{return localStorage.getItem(k)==="1"}catch(e){return false}}function set(v){try{v?localStorage.setItem(k,"1"):localStorage.removeItem(k)}catch(e){}c.checked=v;document.dispatchEvent(new CustomEvent("cfa-done-change",{detail:{key:k,done:v}}))}c.checked=get();c.onchange=function(){set(c.checked)};return{key:k,get:get,set:set}})()</script>\n'
for f in sys.argv[1:]:
    s = open(f).read()
    s = re.sub(r'<style>\.done\{.*?</style>\n<label class="done">.*?</label>\n', '', s, flags=re.S)
    s = re.sub(r'<script>\{var k="cfa-done:.*?</script>\n|<script>window\.cfaDone=.*?</script>\n', '', s, flags=re.S)
    s = re.sub(r'<style>\.done\{float.*?</style>\n<label class="done" title.*?</label>\n', '', s, flags=re.S)
    assert s.count("<article>") == 1 and s.count("</body>") == 1, f
    s = s.replace("<article>\n", "<article>\n" + CSS + LABEL, 1).replace("</body>", JS + "</body>")
    open(f, "w").write(s)
