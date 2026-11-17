import numpy as np
fs = 8000
theta = np.angle(np.roots([1, -0.75, 0.25]))[0]  # angle of the order-2 poles from Unit II example
print("pole angle rad =", round(theta, 4), " freq Hz =", round(theta * fs / (2 * np.pi), 1))
w = np.linspace(0, np.pi, 200001)
z = np.exp(1j * w)
for r in (0.5, 0.95):
    p = r * np.exp(1j * theta)
    # all-pole with a conjugate pole pair, unit numerator (same numerator for both radii)
    H = 1 / ((1 - p / z * 1) * (1 - np.conj(p) / z))
    mag = np.abs(H)
    peak_i = np.argmax(mag)
    peak_db = 20 * np.log10(mag[peak_i])
    f_peak = w[peak_i] * fs / (2 * np.pi)
    half = mag[peak_i] / np.sqrt(2)
    above = np.where(mag >= half)[0]
    bw = (w[above[-1]] - w[above[0]]) * fs / (2 * np.pi)
    print(f"r={r}: peak {peak_db:.2f} dB at {f_peak:.1f} Hz, -3 dB bandwidth {bw:.1f} Hz")
