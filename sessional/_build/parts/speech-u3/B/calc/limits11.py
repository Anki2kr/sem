import numpy as np
# first-order all-pole H(z) = 1/(1 - a z^-1): impulse response h[n] = a^n
for a in (0.99, 1.01):
    print("a =", a, {n: round(a ** n, 4) for n in (0, 10, 50, 100, 200)})
print("pole radius, a=0.99:", abs(0.99), " a=1.01:", abs(1.01))
print("change in a:", round(1.01 - 0.99, 2))
