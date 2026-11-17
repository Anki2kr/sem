# Topic 4.4: decoder synthesis 1/A(z) run on a scaled pulse excitation
import numpy as np
a1, a2 = 0.75, -0.25          # Unit II order-2 example (A(z) = 1 - a1 z^-1 - a2 z^-2)
g = 2.0                       # gain
u = np.zeros(6); u[0] = 1.0   # pulse excitation (codevector)
y = np.zeros(6)
for n in range(6):
    prev1 = y[n-1] if n >= 1 else 0.0
    prev2 = y[n-2] if n >= 2 else 0.0
    y[n] = g * u[n] + a1 * prev1 + a2 * prev2
print("u*g =", g * u)
print("y[n] (1/A(z) output) =", np.round(y, 4))
# check 1/A(z): y[n] - a1 y[n-1] - a2 y[n-2] = g u[n]
resid = [y[n] - (a1*(y[n-1] if n>=1 else 0) + a2*(y[n-2] if n>=2 else 0)) - g*u[n] for n in range(6)]
print("residual check (should be 0):", np.round(resid, 10))
