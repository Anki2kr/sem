# Topics 07-08: matrix factorization and completion (class notes Numericals 1-13, practice answer key)
import numpy as np
from fractions import Fraction as F

print("== Num 1: R = U V^T, rank check")
R1 = np.array([[4, 8], [6, 12]]); U1 = np.array([[4], [6]]); V1 = np.array([[1], [2]])
print(U1 @ V1.T, np.array_equal(U1 @ V1.T, R1), "rank", np.linalg.matrix_rank(R1))

print("== Num 2: reconstruction")
U2 = np.array([[1, 2], [2, 1]]); V2 = np.array([[2, 1], [1, 1]])
print((U2 @ V2.T).tolist())

print("== Num 3-4: dot-product predictions")
ua = np.array([2, 1]); vx = np.array([1, 3]); vy = np.array([2, 1])
print("r_AX", ua @ vx, "r_AY", ua @ vy)

print("== Num 5: error")
r, rh = 4, 3.5
print("e", r - rh, "SE", (r - rh) ** 2)

print("== Num 6: MSE")
act = np.array([4, 5, 2]); pred = np.array([3, 4, 3])
print("sq errors", (act - pred) ** 2, "MSE", ((act - pred) ** 2).mean())

print("== Num 7: one SGD step (notes form p += eta*e*q, q += eta*e*p, simultaneous)")
r, p, q, eta = 5.0, 2.0, 1.0, 0.1
rh = p * q; e = r - rh
p2 = p + eta * e * q; q2 = q + eta * e * p
print("rhat", rh, "e", e, "p'", round(p2, 6), "q'", round(q2, 6), "rhat'", round(p2 * q2, 6))
print("  check: sequential instead (q uses new p) gives rhat'", round(p2 * (q + eta * e * p2), 6))
print("  with the factor 2 of the page-40 derivation (p += 2*alpha*e*q):",
      round((p + 2 * eta * e * q) * (q + 2 * eta * e * p), 6))

print("== Num 8-11: rank-1 completion")
print("Num8 det [[2,4],[3,x]] = 0 -> 2x-12=0 -> x =", F(12, 2))
print("Num9 row2 = 2*row1 -> x =", 2 * 4)
print("Num10 minor [[1,3],[2,x]] det=0 -> x-6=0 -> x =", F(6, 1))
print("Num11 row2 = 2*row1 -> x =", 2 * 6)
# verify each completed matrix has rank 1
for name, M in [("N8", [[2, 4], [3, 6]]), ("N9", [[2, 4, 6], [4, 8, 12], [6, 12, 18]]),
                ("N10", [[1, 2, 3], [2, 4, 6], [3, 6, 9]]), ("N11", [[2, 4, 6], [4, 8, 12], [6, 12, 18]])]:
    print(name, "rank", np.linalg.matrix_rank(np.array(M, dtype=float)))

print("== Num 12-13: baselines")
print("Num12 mean of 4,5,3,4 =", (4 + 5 + 3 + 4) / 4)
print("Num13 4 + 3 - 3.5 =", 4 + 3 - 3.5)

print("== Practice answer key check")
# Q1
R = np.array([[3, 6], [5, 10]]); U = np.array([[3], [5]]); V = np.array([[1], [2]])
print("Q1 exact:", np.array_equal(U @ V.T, R))
print("Q2 3*2+2*1 =", np.array([3, 2]) @ np.array([2, 1]))
print("Q3 (4-3)^2 =", (4 - 3) ** 2)
# Q4: R = [[3,6],[4,x]] rank 1 -> 3x - 24 = 0
print("Q4 det: 3x - 6*4 = 0 -> x =", F(24, 3), "  (notes key says 8/3)")
x = 8
print("   check rank of [[3,6],[4,8]]:", np.linalg.matrix_rank(np.array([[3, 6], [4, 8]], dtype=float)),
      " det", 3 * 8 - 6 * 4)
x_key = F(8, 3)
print("   with x = 8/3 the det is", 3 * float(x_key) - 24, "(not zero)")
# Q5: rows proportional: row2 = 2*row1 -> x = 10; row3 = 3*row1 -> [3,9,15] ok
print("Q5 row2 = 2*[1,3,5] -> x =", 2 * 5)
M5 = np.array([[1, 3, 5], [2, 6, 10], [3, 9, 15]], dtype=float)
print("   rank", np.linalg.matrix_rank(M5))
# Q6
a = np.array([3, 4, 5]); p = np.array([4, 4, 3])
print("Q6 MSE", ((a - p) ** 2).mean(), "=", F(int(((a - p) ** 2).sum()), 3), "=", round(((a - p) ** 2).mean(), 3))
print("Q7 [1,2].[3,2] =", np.array([1, 2]) @ np.array([3, 2]))
