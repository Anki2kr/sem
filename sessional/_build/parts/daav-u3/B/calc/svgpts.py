# Coordinates for the B-group SVG figures (computed, not hand-typed).
import math

def fmt(pts):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)

print("== Fig 3.44 quantizer staircase (3-bit, 0-5 V, rounding)")
LSB = 5 / 8
def q(v):
    k = round(v / LSB)
    k = max(0, min(7, k))
    return k * LSB
N = 16
X0, X1, Y0, SY = 60, 640, 260, 40   # x: t in [0,1]; y: 0 V at 260, 5 V at 60
X = lambda t: X0 + t * (X1 - X0)
Y = lambda v: Y0 - v * SY
sine = [(X(i / 60), Y(2.5 + 2.4 * math.sin(2 * math.pi * i / 60))) for i in range(61)]
stair = []
for k in range(N):
    tk, tk1 = k / N, (k + 1) / N
    vq = q(2.5 + 2.4 * math.sin(2 * math.pi * tk))
    stair.append((X(tk), Y(vq)))
    stair.append((X(tk1), Y(vq)))
print("sine:", fmt(sine))
print("stair:", fmt(stair))
print("levels:", [round(q(2.5 + 2.4*math.sin(2*math.pi*k/N)),3) for k in range(N)])

print("== Fig 3.47 dual-slope integrator output")
t1, t2 = 1000, 360
TT = t1 + t2
XA, XB = 60, 620
XT = lambda t: XA + t / TT * (XB - XA)
YB, YH = 240, 120
pts = [(XT(0), YB), (XT(t1), YB - YH), (XT(TT), YB)]
print("points:", fmt(pts))
print("x(t1)=", round(XT(t1), 1), " x(T)=", round(XT(TT), 1), " peak y=", YB - YH)

print("== Fig 3.50 sample-and-hold waveform")
TS, TRACK = 0.25, 0.3       # sample period 0.25 units, 30% track, 70% hold
XS0, XS1, YS0, SYS = 60, 620, 250, 40   # time 0..2 units; 0 V at 250, 5 V at 50
XS = lambda t: XS0 + t / 2.0 * (XS1 - XS0)
YS = lambda v: YS0 - v * SYS
vin = lambda t: 2.5 + 2.0 * math.sin(2 * math.pi * t)
inp = [(XS(i * 2.0 / 300), YS(vin(i * 2.0 / 300))) for i in range(301)]
out = []
DROOP = 0.05   # exaggerated droop, volts per time unit (figure only)
nper = int(round(2.0 / TS))
for k in range(nper):
    t0 = k * TS
    # track part
    for j in range(0, 11):
        t = t0 + TRACK * TS * j / 10
        out.append((XS(t), YS(vin(t))))
    vhold = vin(t0 + TRACK * TS)
    t_end = t0 + TS
    vend = vhold - DROOP * (1 - TRACK) * TS
    out.append((XS(t_end - 1e-9), YS(vend)))
    out.append((XS(t_end), YS(vend)))
print("input:", fmt(inp))
print("output:", fmt(out))
print("hold level sample V:", [round(vin(k*TS+TRACK*TS),3) for k in range(nper)][:8])

print("== Fig 3.52 full bridge (rotated resistor polygons)")
A = (300, 40); B = (460, 130); C = (300, 220); D = (140, 130)
def mid(p, q_):
    return ((p[0] + q_[0]) / 2, (p[1] + q_[1]) / 2)
def resistor(p, q_, L=20, W=7):
    mx, my = mid(p, q_)
    dx, dy = q_[0] - p[0], q_[1] - p[1]
    d = math.hypot(dx, dy)
    ux, uy = dx / d, dy / d
    nx, ny = -uy, ux
    corners = [(mx - L * ux - W * nx, my - L * uy - W * ny),
               (mx + L * ux - W * nx, my + L * uy - W * ny),
               (mx + L * ux + W * nx, my + L * uy + W * ny),
               (mx - L * ux + W * nx, my - L * uy + W * ny)]
    start = (mx - L * ux, my - L * uy)
    end = (mx + L * ux, my + L * uy)
    return corners, start, end, (mx, my), (nx, ny)
arms = {"AB": (A, B), "BC": (B, C), "CD": (C, D), "DA": (D, A)}
for name, (p, q_) in arms.items():
    corners, s, e, m, n = resistor(p, q_)
    print(name, "poly", fmt(corners), "| line1", fmt([p, s]), "| line2", fmt([e, q_]), "| mid", fmt([m]), "normal", fmt([n]))
