"""Small computed facts for 01 (distances, colour counts), 02 (elbow drops), 04 (forward-selection count)."""
import numpy as np
P = np.array([1.0, 2.0, 3.0]); Q = np.array([4.0, 2.0, 7.0])
d = P - Q
print("diff", d, "Euclid", round(float(np.sqrt(np.sum(d**2))), 4), "Manhattan", float(np.sum(np.abs(d))),
      "Minkowski p=3", round(float(np.sum(np.abs(d)**3))**(1/3), 4), "Hamming (differing positions)", int(np.sum(d != 0)))
print("colours 24-bit", 2**24, " 8-bit", 2**8)
W = {1: 22.3333, 2: 7.25, 3: 3.1667, 4: 1.5}
print("drops", round(W[1]-W[2],4), round(W[2]-W[3],4), round(W[3]-W[4],4))
n, k = 4, 2
print("forward-selection trainings n+(n-1)+...+(n-k) with n=4,k=2:", sum(n - i for i in range(k+1)))
print("PC1 scores variance check (N-1):", round(float(np.sum(np.array([-4.305187,3.736129,5.692828,-5.123769])**2))/3,4))
