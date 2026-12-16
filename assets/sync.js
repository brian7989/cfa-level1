/* Mark done sync: writes progress/done.json in the repo via the GitHub contents API.
   Token (fine-grained, Contents read/write on brian7989/cfa-level1 only) lives in this browser's localStorage.
   Hooks window.cfaDone's "cfa-done-change" event. No token = local-only, nothing breaks. */
(function () {
  var file = location.pathname.split("/").pop(), REPO = "brian7989/cfa-level1", PATH = "progress/done.json", CFG = "cfa-sync", PEND = "cfa-pending";
  function ls(k, v) { try { if (v === undefined) return localStorage.getItem(k); if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) {} return null; }
  function token() { return ls(CFG); }
  var css = document.createElement("style");
  css.textContent = ".stoast{position:fixed;left:50%;bottom:20px;transform:translateX(-50%);z-index:9;max-width:min(92vw,420px);padding:12px 16px;border-radius:14px;background:var(--card,#fff);border:1px solid var(--line,#e8e6dc);box-shadow:0 6px 24px rgba(0,0,0,.12);font:14px/1.5 inherit;color:var(--ink,#141413)}.stoast input{display:block;width:100%;margin:8px 0;padding:8px 10px;font:13px ui-monospace,Menlo,monospace;border:1px solid var(--line,#e8e6dc);border-radius:8px;background:var(--bg,#faf9f5);color:inherit}.stoast button{font:600 13px inherit;border:0;border-radius:999px;padding:7px 16px;background:#d97757;color:#fff;cursor:pointer;margin-right:8px}.stoast a{color:var(--clayd,#b85c3e);cursor:pointer;font-size:13px}";
  document.head.appendChild(css);
  var toast;
  function say(html, ms) { if (toast) toast.remove(); toast = document.createElement("div"); toast.className = "stoast"; toast.innerHTML = html; document.body.appendChild(toast); if (ms) setTimeout(function () { if (toast) toast.remove(); }, ms); return toast; }
  function b64(s) { return btoa(unescape(encodeURIComponent(s))); }
  function unb64(s) { return decodeURIComponent(escape(atob(s.replace(/\n/g, "")))); }
  async function call(method, body) {
    return fetch("https://api.github.com/repos/" + REPO + "/contents/" + PATH + (method === "GET" ? "?ref=main&t=" + Date.now() : ""), {
      method: method, headers: { Authorization: "Bearer " + token(), Accept: "application/vnd.github+json", "Content-Type": "application/json" }, body: body ? JSON.stringify(body) : undefined });
  }
  async function write(done) {
    for (var i = 0; i < 3; i++) {
      var r = await call("GET"), cur = { done: {} }, sha;
      if (r.status === 200) { var j = await r.json(); sha = j.sha; try { cur = JSON.parse(unb64(j.content)); } catch (e) {} }
      else if (r.status !== 404) throw new Error(r.status === 401 || r.status === 403 ? "auth" : "http " + r.status);
      cur.done = cur.done || {};
      if (!!cur.done[file] === done) return; // already in that state: no commit
      if (done) cur.done[file] = new Date().toISOString(); else delete cur.done[file];
      cur.updated_at = new Date().toISOString();
      var p = await call("PUT", { message: "progress: " + file + (done ? " done" : " undone"), branch: "main", content: b64(JSON.stringify(cur, null, 2) + "\n"), sha: sha });
      if (p.ok) return;
      if (p.status === 409 || p.status === 422) continue;
      throw new Error(p.status === 401 || p.status === 403 || p.status === 404 ? "auth" : "http " + p.status);
    }
    throw new Error("conflict");
  }
  var want, timer, running = false;
  function sync(done) { want = done; clearTimeout(timer); timer = setTimeout(flush, 2000); } // ~2s after the last click
  async function flush() {
    if (running) { timer = setTimeout(flush, 500); return; } // one write at a time
    var done = want;
    if (!token()) return setup(done);
    running = true; ls(PEND, "1");
    try { await write(done); if (want === done) ls(PEND, null); say("Progress synced ✓", 1800); }
    catch (e) { if (e.message === "auth") { ls(CFG, null); setup(done, "That token was rejected. Paste a new one."); } else say("Saved here; sync failed (" + e.message + "). Will retry next time.", 3500); }
    running = false;
    if (want !== done) flush(); // changed while writing
  }
  function setup(done, why) {
    try { if (sessionStorage.getItem("cfa-sync-skip") === "1") return; } catch (e) {}
    var t = say((why ? why + "<br>" : "") + "<b>Sync your progress?</b> Paste a GitHub token (fine-grained, only <code>cfa-level1</code>, Contents: read and write). Stored in this browser only.<input type='password' placeholder='github_pat_…' aria-label='Token'><button>Save</button><a>Not now</a>");
    t.querySelector("button").onclick = function () { var v = t.querySelector("input").value.trim(); if (!v) return; ls(CFG, v); t.remove(); sync(done); };
    t.querySelector("a").onclick = function () { try { sessionStorage.setItem("cfa-sync-skip", "1"); } catch (e) {} t.remove(); };
  }
  if (/[?&]sync\b/.test(location.search) && !token()) setup(window.cfaDone ? window.cfaDone.get() : false); // open any lesson with ?sync to set the token
  document.addEventListener("cfa-done-change", function (e) { sync(e.detail.done); });
  if (ls(PEND) && token() && window.cfaDone) sync(window.cfaDone.get());
})();
