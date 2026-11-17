# Topic 4.2: SGD (2 steps), batch GD (1 step), MapReduce gradient sum, on the same 3 points.
# Model: yhat = b0 + b1*x ; per-sample cost J_i = 1/2 (yhat_i - y_i)^2 ; grad J_i = (yhat_i - y_i) * (1, x_i)
# Batch: beta := beta - alpha * (1/m) * sum grad J_i   ;  SGD: beta := beta - alpha * grad J_i
data = [(1, 2), (2, 3), (3, 5)]
alpha = 0.1
b0, b1 = 0.0, 0.0
print("start b0 =", b0, " b1 =", b1, " alpha =", alpha)

print("--- SGD (one sample per update) ---")
for step, (x, y) in enumerate(data[:2], 1):
    yhat = b0 + b1 * x
    err = yhat - y
    g0, g1 = err * 1, err * x
    nb0, nb1 = b0 - alpha * g0, b1 - alpha * g1
    print(f"step {step}: x={x} y={y} yhat={yhat:.4f} err={err:.4f} grad=({g0:.4f},{g1:.4f}) "
          f"-> b0={nb0:.4f} b1={nb1:.4f}")
    b0, b1 = nb0, nb1

print("--- Batch GD (all 3 samples, one update) from (0,0) ---")
b0, b1 = 0.0, 0.0
m = len(data)
s0 = s1 = 0.0
for x, y in data:
    err = (b0 + b1 * x) - y
    s0 += err
    s1 += err * x
g0, g1 = s0 / m, s1 / m
print("sum err =", s0, " sum err*x =", s1, " mean grad =", round(g0, 4), round(g1, 4))
print("batch new b0 =", round(b0 - alpha * g0, 4), " b1 =", round(b1 - alpha * g1, 4))

print("--- MapReduce: 2 mappers, reducer sums, then divides by m ---")
def mapper(shard, b0, b1):
    s0 = sum((b0 + b1 * x) - y for x, y in shard)
    s1 = sum(((b0 + b1 * x) - y) * x for x, y in shard)
    return s0, s1
p1 = mapper(data[:2], 0.0, 0.0)
p2 = mapper(data[2:], 0.0, 0.0)
print("map 1 partial =", p1, " map 2 partial =", p2)
R0, R1 = p1[0] + p2[0], p1[1] + p2[1]
print("reduce sums =", (R0, R1), " divided by m =", round(R0 / m, 4), round(R1 / m, 4))
print("matches batch gradient:", abs(R0 / m - g0) < 1e-12 and abs(R1 / m - g1) < 1e-12)

print("--- mini-batch b=2 (samples 1,2) one update from (0,0) ---")
mb0 = sum((0 - y) for x, y in data[:2]) / 2
mb1 = sum((0 - y) * x for x, y in data[:2]) / 2
print("mini grad =", round(mb0, 4), round(mb1, 4), " new b0 =", round(-alpha * mb0, 4), " b1 =", round(-alpha * mb1, 4))
