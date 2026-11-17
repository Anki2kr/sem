"""Generate computed SVG coordinates for ml-u3-A figures (k-means scatter, elbow, PCA scatter, scree, rings)."""
import numpy as np

def f(v):
    return f"{v:.1f}"

# ---- Fig 3.x k-means final clusters (scale 40 px per unit, origin (50,290)) ----
def px(x, y, s=40, ox=50, oy=290):
    return ox + s * x, oy - s * y

out = []
out.append("<!-- KMEANS SCATTER -->")
out.append('<svg class="sv" viewBox="0 0 360 330" width="360">')
out.append('<path class="arr" d="M50 290 H330"/><path class="arr" d="M50 290 V25"/>')
out.append('<text class="s" x="336" y="294">x1</text><text class="s" x="34" y="26">x2</text>')
for k in range(1, 6):
    x, _ = px(k, 0)
    out.append(f'<text class="s" x="{f(x)}" y="308">{k}</text>')
    _, y = px(0, k)
    out.append(f'<text class="s" x="34" y="{f(y+4)}">{k}</text>')
c1 = [(1, 1), (2, 1), (2, 3), (3, 2)]
c2 = [(4, 3), (5, 5)]
for x, y in c1:
    X, Y = px(x, y)
    out.append(f'<circle class="dot" cx="{f(X)}" cy="{f(Y)}" r="6"/>')
for x, y in c2:
    X, Y = px(x, y)
    out.append(f'<rect class="hi" x="{f(X-6)}" y="{f(Y-6)}" width="12" height="12"/>')
v1 = px(2, 1.75)
v2 = px(4.5, 4.0)
out.append(f'<circle class="none acc" cx="{f(v1[0])}" cy="{f(v1[1])}" r="11"/>')
out.append(f'<text class="l" x="{f(v1[0]+15)}" y="{f(v1[1]+5)}">v1 (2, 1.75)</text>')
out.append(f'<circle class="none acc" cx="{f(v2[0])}" cy="{f(v2[1])}" r="11"/>')
out.append(f'<text class="l" x="{f(v2[0]+15)}" y="{f(v2[1]+5)}">v2 (4.5, 4)</text>')
out.append('<text class="s" x="190" y="326">dot = cluster 1, square = cluster 2, ring = centre</text>')
out.append("</svg>")
print("\n".join(out))
print()

# ---- Fig 3.x elbow plot (WCSS for k = 1..4; origin (60,250), 9 px per unit WCSS) ----
wcss = {1: 22.3333, 2: 7.25, 3: 3.1667, 4: 1.5}
xs = {1: 100, 2: 170, 3: 240, 4: 310}
out = ["<!-- ELBOW -->", '<svg class="sv" viewBox="0 0 360 300" width="360">',
       '<path class="arr" d="M60 250 H345"/><path class="arr" d="M60 250 V25"/>',
       '<text class="s" x="34" y="30">WCSS</text>', '<text class="s" x="300" y="290">k</text>']
pts = []
for k, w in wcss.items():
    X = xs[k]
    Y = 250 - 9 * w
    pts.append(f"{f(X)},{f(Y)}")
out.append(f'<polyline class="acc none" points="{" ".join(pts)}"/>')
for k, w in wcss.items():
    X = xs[k]
    Y = 250 - 9 * w
    out.append(f'<circle class="dot" cx="{f(X)}" cy="{f(Y)}" r="5"/>')
    out.append(f'<text class="l" x="{f(X+10)}" y="{f(Y-8)}">{w:.2f}</text>')
    out.append(f'<text class="s" x="{f(X)}" y="268">{k}</text>')
out.append('<text class="s" x="60" y="290">elbow: bend after k = 2</text>')
out.append("</svg>")
print("\n".join(out))
print()

# ---- PCA scatter with PC axes through the mean (scale 20 px/unit, origin (50,340)) ----
def pxp(x, y, s=20, ox=50, oy=340):
    return ox + s * x, oy - s * y

e1 = np.array([0.5574, -0.8303])
e2 = np.array([0.8303, 0.5574])
mean = np.array([8.0, 8.5])
pts_data = np.array([[4, 11], [8, 4], [13, 5], [7, 14]], dtype=float)
out = ["<!-- PCA SCATTER -->", '<svg class="sv" viewBox="0 0 380 370" width="380">',
       '<path class="arr" d="M50 340 H360"/><path class="arr" d="M50 340 V20"/>',
       '<text class="s" x="366" y="344">X1</text><text class="s" x="34" y="24">X2</text>']
for k in (2, 4, 6, 8, 10, 12, 14):
    X, _ = pxp(k, 0)
    out.append(f'<text class="s" x="{f(X)}" y="356">{k}</text>')
for k in (2, 4, 6, 8, 10, 12, 14, 16):
    _, Y = pxp(0, k)
    out.append(f'<text class="s" x="30" y="{f(Y+4)}">{k}</text>')
# PC lines (t = 6 units)
for vec, name, cls in ((e1, "PC1", "acc"), (e2, "PC2", "dash")):
    a = pxp(*(mean - 6 * vec))
    b = pxp(*(mean + 6 * vec))
    out.append(f'<line class="{cls}" x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}"/>')
    lab = pxp(*(mean + 6.8 * vec))
    out.append(f'<text class="l" x="{f(lab[0]+4)}" y="{f(lab[1]+4)}">{name}</text>')
for x, y in pts_data:
    X, Y = pxp(x, y)
    out.append(f'<circle class="dot" cx="{f(X)}" cy="{f(Y)}" r="6"/>')
    out.append(f'<text class="l" x="{f(X+10)}" y="{f(Y+5)}">({int(x)},{int(y)})</text>')
mx, my = pxp(*mean)
out.append(f'<circle class="none acc" cx="{f(mx)}" cy="{f(my)}" r="5"/>')
out.append(f'<text class="l" x="{f(mx+9)}" y="{f(my+18)}">mean (8, 8.5)</text>')
out.append("</svg>")
print("\n".join(out))
print()

# ---- Scree plot (eigenvalues 30.3849, 6.6151; baseline y=220; 5 px per unit) ----
lam = [30.3849, 6.6151]
share = [l / sum(lam) * 100 for l in lam]
out = ["<!-- SCREE -->", '<svg class="sv" viewBox="0 0 320 260" width="320">',
       '<path class="arr" d="M40 220 H300"/><path class="arr" d="M40 220 V25"/>']
for i, (l, s_) in enumerate(zip(lam, share)):
    h = 5 * l
    x = 90 + 130 * i
    y = 220 - h
    out.append(f'<rect class="{"hi" if i == 0 else "none acc"}" x="{f(x)}" y="{f(y)}" width="60" height="{f(h)}"/>')
    out.append(f'<text x="{f(x+30)}" y="{f(y-10)}">{l:.2f}</text>')
    out.append(f'<text class="s" x="{f(x+30)}" y="{f(y-26)}">{s_:.1f} %</text>')
    out.append(f'<text class="s" x="{f(x+30)}" y="240">PC{i+1}</text>')
out.append('<text class="s" x="160" y="22">eigenvalue (variance) per PC</text>')
out.append("</svg>")
print("\n".join(out))
print()

# ---- Two concentric rings (radius 1 and 3; scale 45 px/unit; centre (160,160)) ----
ang = np.arange(8) * 2 * np.pi / 8
out = ["<!-- RINGS -->", '<svg class="sv" viewBox="0 0 320 320" width="320">',
       '<circle class="none dash" cx="160" cy="160" r="45"/>',
       '<circle class="none dash" cx="160" cy="160" r="135"/>']
for a in ang:
    X = 160 + 45 * np.cos(a)
    Y = 160 - 45 * np.sin(a)
    out.append(f'<circle class="dot" cx="{X:.1f}" cy="{Y:.1f}" r="5"/>')
for a in ang:
    X = 160 + 135 * np.cos(a)
    Y = 160 - 135 * np.sin(a)
    out.append(f'<rect class="hi" x="{X-5:.1f}" y="{Y-5:.1f}" width="10" height="10"/>')
out.append('<text class="s" x="160" y="312">inner ring (dots) and outer ring (squares)</text>')
out.append("</svg>")
print("\n".join(out))
