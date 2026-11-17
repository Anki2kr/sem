"""Stripped view of a fragment line range: figures -> [[FIG n: caption]], programs -> [[PROG file]] (code kept short)."""
import sys as _s; _s.stdout.reconfigure(encoding="utf-8")
import re, sys
from pathlib import Path
frag, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
lines = Path(frag).read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
s = "\n".join(lines[a-1:b])
s = re.sub(r'<figure class="fig">.*?<figcaption>(.*?)</figcaption>.*?</figure>',
           lambda m: "[[FIG " + re.sub(r"<[^>]+>", "", m.group(1)) + "]]", s, flags=re.S)
s = re.sub(r'<pre class="code" data-file="([^"]+)"([^>]*)>.*?</pre>\s*<pre class="out">(.*?)</pre>',
           lambda m: f"[[PROG {m.group(1)} {m.group(2).strip()}]]\n[[OUT]] " + re.sub(r"<[^>]+>","",m.group(3)).replace("\n"," / ")[:400], s, flags=re.S)
s = re.sub(r'<pre class="code" data-file="([^"]+)"([^>]*)>.*?</pre>', lambda m: f"[[PROG-NOOUT {m.group(1)}]]", s, flags=re.S)
s = re.sub(r'<pre class="code">.*?</pre>', "[[CODE-NODATA]]", s, flags=re.S)
s = re.sub(r'<pre class="out">.*?</pre>', "[[OUT-orphan]]", s, flags=re.S)
print(s)
