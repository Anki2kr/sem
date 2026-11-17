# Topic 4.6: state-save toy. Synthesis filter 1/(1 - 0.5 z^-1): y[n] = u[n] + 0.5 y[n-1]; saved memory y[-1] = 2
import numpy as np
a = 0.5
s0 = 2.0                          # saved filter state (memory) at the start of the subframe
x = np.array([1.8, 1.4, 0.6])     # target vector for the subframe (toy)
cands = {"c1": np.array([1.0, 0.0, 0.0]),
         "c2": np.array([0.0, 1.0, 0.0]),
         "c3": np.array([0.0, 0.0, 1.0])}
def run(u, state):
    y, prev = [], state
    for un in u:
        prev = un + a * prev
        y.append(prev)
    return np.array(y)
best = None
for name, c in cands.items():
    yk = run(c, s0)                       # restore state s0, filter the candidate
    xy, yy = x @ yk, yk @ yk
    g = xy / yy
    E = float(np.sum((x - g * yk) ** 2))
    print(f"{name}: restore state {s0}, filter c={c} -> y={np.round(yk,4)}, x.y={xy:.4f}, yy={yy:.4f}, g={g:.4f}, E={E:.4f}")
    if best is None or E < best[1]:
        best = (name, E, g, yk)
name, E, g, yk = best
print("winner", name, "E =", round(E, 4), "gain =", round(g, 4))
# advance state: filter the winner (scaled by g) from s0; new memory = last output sample
new_out = run(g * cands[name], s0)
print("winner output with gain:", np.round(new_out, 4), " new state =", round(new_out[-1], 4))
# check: same as running the full filter from the state
print("check via ZIR+ZSR at n=2 for winner:", round(s0 * a**3 + (g * cands[name] @ np.array([a**2, a, 1.0])), 4))
