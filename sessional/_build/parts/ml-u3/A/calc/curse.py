"""Fraction of the cube [-1,1]^d that lies inside the inscribed unit ball (exact formula)."""
import math
for d in (2, 3, 4, 10):
    vball = math.pi ** (d / 2) / math.gamma(d / 2 + 1)
    frac = vball / 2 ** d
    print(f"d={d}: unit-ball volume={vball:.6f}, cube volume={2**d}, fraction inside ball={frac:.6f} ({frac*100:.4f} %)")
