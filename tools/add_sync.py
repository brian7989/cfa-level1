"""Idempotently load assets/sync.js in lesson pages (quiz tap-to-answer, one-tap submit, Mark done sync).
Usage: python3 tools/add_sync.py file.html ..."""
import sys, os
for f in sys.argv[1:]:
    s = open(f).read()
    if "assets/sync.js" in s: continue
    depth = os.path.relpath(f, ".").count(os.sep)
    tag = '<script src="%sassets/sync.js" defer></script>\n' % ("../" * depth)
    assert s.count("</body>") == 1, f
    open(f, "w").write(s.replace("</body>", tag + "</body>"))
