# Topic 4.1 numbers: FS-1016 bit rate and a toy excitation (adaptive + fixed codebook)
import numpy as np

# FS-1016 (fact sheet): 144 bits per 30 ms frame, 4 subframes of 7.5 ms
bits_frame = 144
frame_s = 0.030
sub_s = 0.0075
print("FS-1016 bit rate =", bits_frame, "/", frame_s, "=", round(bits_frame / frame_s, 1), "bps")
print("subframes per frame =", round(frame_s / sub_s), " avg bits per subframe =", bits_frame / 4)
print("check 4 x 7.5 ms =", round(4 * 7.5, 1), "ms")
print("rate in kbps =", round(bits_frame / frame_s / 1000, 1))
# compare with G.711 PCM 64 kbps (fact sheet)
print("64 kbps / 4.8 kbps =", round(64 / 4.8, 2), "times fewer bits")

# Toy excitation u[n] = beta*u[n-T] + g*c_k[n]
beta, g, T = 0.8, 1.0, 3
past_u = [0.0, 0.0, 0.0]          # u[-3], u[-2], u[-1] (empty buffer)
c = np.array([1.0, 0.0, -1.0, 0.0, 0.0, 0.0])  # fixed codevector c_k (sparse)
u_hist = list(past_u)
out = []
for n in range(len(c)):
    un = beta * u_hist[-T] + g * c[n]
    u_hist.append(un)
    out.append(round(un, 4))
print("toy u[n] for n=0..5 =", out)
