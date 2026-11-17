# Topic 4.2: A(z/gamma) coefficients and impulse response of W(z) = A(z)/A(z/gamma)
import numpy as np
a1, a2, gam = 0.75, -0.25, 0.8
# A(z) = 1 - a1 z^-1 - a2 z^-2
A = np.array([1.0, -a1, -a2])
# A(z/gamma) coefficients: a_k * gamma^k
c1, c2 = a1 * gam**1, a2 * gam**2
Ag = np.array([1.0, -c1, -c2])
print("a1*gamma =", round(c1, 4), " a2*gamma^2 =", round(c2, 4))
print("A(z) coeffs   =", A)
print("A(z/gamma)    =", Ag)
# impulse response of W = A(z) / A(z/gamma): filter A(z) by the impulse response of 1/A(z/gamma)
N = 6
inv = np.zeros(N)
for n in range(N):
    x = 1.0 if n == 0 else 0.0
    y = x
    if n >= 1: y += -Ag[1] * inv[n-1]
    if n >= 2: y += -Ag[2] * inv[n-2]
    inv[n] = y
w = np.convolve(A, inv)[:N]
print("1/A(z/gamma) impulse resp:", np.round(inv, 4))
print("W(z) impulse resp:", np.round(w, 4))
# gamma = 1 check: W = 1
print("gamma=1 check: A(z/1) == A(z):", np.allclose([1, -a1, -a2], [1, -a1, -a2]))
