"""Idempotently add the floating 'Mark done' pill to lesson pages (replaces any older Mark done variant).
Usage: python3 tools/add_done.py file.html ...
State: localStorage 'cfa-done:<filename>' = '1' when done. API: window.cfaDone = {key, get(), set(bool)};
set() fires a 'cfa-done-change' event on document (detail: {key, done}); assets/sync.js listens to it."""
import sys, re
CSS = '''<style id="done-css">article{padding-bottom:calc(96px + env(safe-area-inset-bottom))}
.donebar{position:fixed;left:50%;bottom:calc(14px + env(safe-area-inset-bottom));z-index:50;transform:translate(-50%,0);transition:transform .25s ease,opacity .25s ease,color .15s;display:flex;align-items:center;gap:8px;padding:8px 16px 8px 9px;border:1px solid var(--line,#e8e6dc);border-radius:999px;background:color-mix(in srgb,var(--bg,#faf9f5) 80%,transparent);-webkit-backdrop-filter:blur(14px) saturate(1.4);backdrop-filter:blur(14px) saturate(1.4);box-shadow:0 4px 18px rgba(20,20,19,.10);color:var(--mute,#6b6a64);font:500 14px "Pretendard Variable",Pretendard,sans-serif;cursor:pointer;-webkit-tap-highlight-color:transparent}
.donebar.hide{transform:translate(-50%,calc(100% + 28px + env(safe-area-inset-bottom)));opacity:0;pointer-events:none}
.donebar:hover,.donebar[aria-pressed=true]{color:var(--clayd,#b85c3e)}
.donebar svg{width:24px;height:24px;flex:none}.donebar .tr{fill:none;stroke:var(--line,#e8e6dc);stroke-width:2.5}.donebar .pg{fill:none;stroke:#d97757;stroke-width:2.5;stroke-linecap:round;transform:rotate(-90deg);transform-origin:12px 12px;transition:stroke-dashoffset .12s}.donebar .ck{fill:none;stroke:#fff;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;opacity:0}
.donebar[aria-pressed=true] .ctr{fill:#d97757}.donebar[aria-pressed=true] .ck{opacity:1}.donebar .ctr{fill:none}.donebar .on{display:none}.donebar[aria-pressed=true] .on{display:inline}.donebar[aria-pressed=true] .off{display:none}
.donebar:focus-visible{outline:2px solid #d97757;outline-offset:2px}@media print{.donebar{display:none}}</style>
'''
BTN = '''<button type="button" class="donebar" id="mark-done" aria-pressed="false" title="Saved in this browser only"><svg viewBox="0 0 24 24" aria-hidden="true"><circle class="tr" cx="12" cy="12" r="10"/><circle class="pg" cx="12" cy="12" r="10" stroke-dasharray="62.83" stroke-dashoffset="62.83"/><circle class="ctr" cx="12" cy="12" r="8"/><path class="ck" d="M8.3 12.4l2.6 2.6 4.8-5.2"/></svg><span class="off">Mark done</span><span class="on">Done</span></button>
'''
JS = '''<script id="done-js">window.cfaDone=(function(){var k="cfa-done:"+location.pathname.split("/").pop(),b=document.getElementById("mark-done"),pg=b.querySelector(".pg"),de=document.documentElement,last=0;
function get(){try{return localStorage.getItem(k)==="1"}catch(e){return false}}
function paint(v){b.setAttribute("aria-pressed",v?"true":"false")}
function set(v){try{v?localStorage.setItem(k,"1"):localStorage.removeItem(k)}catch(e){}paint(v);document.dispatchEvent(new CustomEvent("cfa-done-change",{detail:{key:k,done:v}}))}
b.onclick=function(){set(!get())};paint(get());
function upd(){var y=window.scrollY,max=de.scrollHeight-innerHeight,p=max>0?Math.min(1,y/max):1;pg.style.strokeDashoffset=62.83*(1-p);
b.classList.toggle("hide",y>last+4&&y>120&&max-y>160);if(Math.abs(y-last)>4)last=y}
addEventListener("scroll",upd,{passive:true});addEventListener("resize",upd);upd();
return{key:k,get:get,set:set}})()</script>
'''
for f in sys.argv[1:]:
    s = open(f).read()
    s = re.sub(r'<style>\.done\{.*?</style>\n<label class="done".*?</label>\n', '', s, flags=re.S)
    s = re.sub(r'<style>\.done\{float.*?</style>\n<label class="done".*?</label>\n', '', s, flags=re.S)
    s = re.sub(r'<style id="done-css">.*?</style>\n', '', s, flags=re.S)
    s = re.sub(r'<button type="button" class="donebar".*?</button>\n', '', s, flags=re.S)
    s = re.sub(r'<script>\{var k="cfa-done:.*?</script>\n|<script>window\.cfaDone=.*?</script>\n|<script id="done-js">.*?</script>\n', '', s, flags=re.S)
    assert s.count("</article>") == 1 and s.count("</body>") == 1, f
    s = s.replace("</article>", "</article>\n" + CSS + BTN, 1)
    s = s.replace("</body>", JS + "</body>", 1)
    open(f, "w").write(s)
