"""Render pages at a real 390x844 phone viewport and list anything wider than the screen.

Usage: python phone_check.py [page.html ...]   (default: the 4 end-sem subjects' predicted,
       full-notes and full-revision pages). Needs the preview server: python serve.py
Prints, per page, the page width and each table / figure / code block that overflows.
Code blocks (pre) are allowed to scroll sideways; they are listed separately.
"""
import sys
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8000/"
pages = sys.argv[1:] or [f"{k}-{p}.html" for k in ("java", "daav", "speech", "ml")
                         for p in ("predicted", "full-notes", "full-revision")]

JS = """() => {
  const W = document.documentElement.clientWidth, out = [];
  for (const el of document.querySelectorAll('main table, main figure, main .tw, main .boxes, main pre')) {
    const r = el.getBoundingClientRect(), wide = Math.max(el.scrollWidth, r.width);
    if (r.right > W + 1 || el.scrollWidth > el.clientWidth + 1) {
      const cap = (el.closest('figure')?.querySelector('figcaption')?.innerText
                   || el.innerText || '').trim().slice(0, 50).replace(/\\s+/g, ' ');
      out.push([el.tagName.toLowerCase(), Math.round(wide), cap]);
    }
  }
  if (document.documentElement.scrollWidth > W + 1) {   // name what pushes the page itself wider
    for (const el of document.querySelectorAll('main *')) {
      const r = el.getBoundingClientRect();
      if (r.right > W + 1 && !el.closest('pre, .tw, .canvas') && el.children.length === 0) {
        out.push(['PAGE:' + el.tagName.toLowerCase() + '.' + el.className, Math.round(r.right),
                  (el.innerText || '').trim().slice(0, 50)]);
        if (out.length > 30) break;
      }
    }
  }
  return {page: document.documentElement.scrollWidth, W, out};
}"""

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    bad = 0
    for name in pages:
        pg.goto(BASE + name, wait_until="load")
        r = pg.evaluate(JS)
        real = [o for o in r["out"] if o[0] != "pre"]
        pre = len(r["out"]) - len(real)
        bad += len(real) + (r["page"] > r["W"])
        print(f"== {name}: page {r['page']}px / screen {r['W']}px | overflowing: {len(real)} | code blocks that scroll: {pre}")
        for o in real[:12]:
            print("   ", ascii(o))
    b.close()
    sys.exit(1 if bad else 0)
