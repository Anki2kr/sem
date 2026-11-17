import numpy as np

print("== 08 LPC model: order-2 gain from Unit II example ==")
R = np.array([5.0, 3.0, 1.0])
A = np.array([[R[0], R[1]], [R[1], R[0]]])
a = np.linalg.solve(A, np.array([R[1], R[2]]))
E2 = R[0] - a[0] * R[1] - a[1] * R[2]
G = np.sqrt(E2)
print("a1, a2 =", a, " E2 =", E2, " G = sqrt(E2) =", round(G, 4))

print("== 08 pitch / excitation ==")
fs = 8000
for F0 in (125.0,):
    T0 = 1 / F0
    Ts = fs / F0
    print("F0", F0, "T0 ms", T0 * 1000, "lag samples", Ts)
frame = 160  # 20 ms at 8 kHz
pulses = list(range(0, frame, 64))
print("pulses in 20 ms frame at n =", pulses, "count", len(pulses))

print("== 08 impulse response of G/(1 - 0.75 z^-1 + 0.25 z^-2), u = unit impulse ==")
h = np.zeros(8)
x = np.zeros(8)
u = np.zeros(8); u[0] = 1
for n in range(8):
    x[n] = (0.75 * (x[n-1] if n-1 >= 0 else 0) - 0.25 * (x[n-2] if n-2 >= 0 else 0)) + G * u[n]
print("h[n] =", np.round(x, 4))

print("== 09 bit rates ==")
print("GSM bits/s =", 260 / 0.020, " samples per 20 ms =", 0.020 * 8000)
print("LPC-10 frame samples =", 0.0225 * 8000, " duration ms =", 180 / 8000 * 1000, " bps =", 54 / (180 / 8000))

print("== 10 voicing features, Frame A and Frame B (same frames as Unit II) ==")
frames = {
    "A": np.array([2, 4, 6, 5, 3, 1, -1, -2], dtype=float),
    "B": np.array([-2, -1, 1, -2, 3, 1, 2, -1], dtype=float),
}
for name, x in frames.items():
    N = len(x)
    E = np.sum(x ** 2)
    sg = np.sign(x)
    Z = np.sum(np.abs(sg[1:] - sg[:-1])) / (2 * N)
    R0 = np.sum(x ** 2)
    R1 = np.sum(x[1:] * x[:-1])
    k1 = R1 / R0
    a1 = k1
    e = x[1:] - a1 * x[:-1]
    Ex = R0 / N
    Ee = np.sum(e ** 2) / (N - 1)
    Gp = 10 * np.log10(Ex / Ee)
    nz = int(np.sum(sg[1:] != sg[:-1]))
    print(name, "x=", x.tolist())
    print("  energy E =", E, " sign changes =", nz, " ZCR =", round(Z, 4), " (1/2N normalisation, N =", N, ")")
    print("  R(0) =", R0, " R(1) =", R1, " R(1)/R(0) =", round(k1, 5), " ->", round(k1, 4))
    print("  sigma_x^2 =", Ex, " sum e^2 =", round(np.sum(e ** 2), 4), " sigma_e^2 =", round(Ee, 4), " Gp =", round(Gp, 3), "dB")
    print("  residual e[n] for n=1..7 =", np.round(e, 3).tolist())

print("== 11 pole sensitivity: H = 1/(1 - a z^-1) impulse response h[n] = a^n ==")
for a1 in (0.99, 1.01):
    vals = {n: round(a1 ** n, 4) for n in (0, 10, 50, 100, 200)}
    print("a =", a1, vals, " pole |z| =", a1)
