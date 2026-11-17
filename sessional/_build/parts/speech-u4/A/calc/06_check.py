# Recheck topic 4.6 advance step: filter run on g*c1 from saved state s0=2
import numpy as np
a, s0 = 0.5, 2.0
c1 = np.array([1.0, 0.0, 0.0]); g = 1.0095
def run(u, state):
    y, prev = [], state
    for un in u:
        prev = un + a * prev
        y.append(prev)
    return np.array(y)
H = np.array([[1,0,0],[0.5,1,0],[0.25,0.5,1.0]])
zir = run(np.zeros(3), s0)
print("g*y1 (no state)      =", np.round(g * (H @ c1), 4))
print("ZIR + g*H c1         =", np.round(zir + g * (H @ c1), 4))
print("run(g*c1 from s0)    =", np.round(run(g * c1, s0), 4))
print("new state (last)    =", round(run(g * c1, s0)[-1], 4))
