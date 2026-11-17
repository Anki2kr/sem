# Topic 4.4: imbalance example (accuracy trap, balanced class weights) and SMOTE interpolation geometry.
n_total, n_fraud = 1000, 1
n_normal = n_total - n_fraud
acc_always_normal = n_normal / n_total
print("always-normal accuracy =", round(acc_always_normal * 100, 1), "%")
print("fraud recall of always-normal =", 0 / n_fraud)

# sklearn-style 'balanced' weight: w_c = N / (K * n_c)
K = 2
w_normal = n_total / (K * n_normal)
w_fraud = n_total / (K * n_fraud)
print("balanced weights: normal =", round(w_normal, 4), " fraud =", w_fraud)

# SMOTE: synthetic = a + t*(b - a), t in [0,1] (b is one of a's minority neighbours)
a, b = (2.0, 2.0), (6.0, 4.0)
for t in (0.25, 0.5):
    s = (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
    print("t =", t, "synthetic =", s)
