import re, glob
pat = re.compile(r'<div class="(tree|chain|flow|stack|boxes c\d)">(.*?)</div></div><figcaption>', re.S)
for f in sorted(glob.glob('0*.html')):
    t = open(f, encoding='utf-8').read()
    for m in pat.finditer(t):
        for x in re.findall(r'\$[^$]*\$', m.group(2)):
            print(f, '|', m.group(1), '|', x)
