import re, glob
pat = re.compile(r'(<div class="(?:tree|chain|flow|stack|boxes c\d)">)(.*?)(</div></div><figcaption>)', re.S)
total = 0
for f in sorted(glob.glob('0*.html')):
    t = open(f, encoding='utf-8').read()
    def fix(m):
        global total
        body, c = re.subn(r'<(?=\s)', '&lt;', m.group(2))
        total += c
        return m.group(1) + body + m.group(3)
    t2 = pat.sub(fix, t)
    if t2 != t:
        open(f, 'w', encoding='utf-8', newline='').write(t2)
print('escaped', total)
