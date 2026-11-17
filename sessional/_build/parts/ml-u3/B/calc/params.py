# storage of a rating matrix vs its factors (illustrative sizes, arithmetic only)
for m, n, k in [(5, 10, 2), (1000, 1000, 20)]:
    full = m * n; fac = m * k + n * k
    print(f"m={m} n={n} k={k}: full cells {full}, factor parameters m*k + n*k = {fac}, ratio {fac/full:.4f}")
# iris-style RF feature count
import math
print("sqrt(13)=", round(math.sqrt(13), 3), " 13/3=", round(13/3, 3))
