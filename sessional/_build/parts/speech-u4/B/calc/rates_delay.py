"""Topics 4.10-4.14: LD-CELP, ACELP, G.726, G.728, G.729 numbers.

Facts used come only from the ENDSEM.md fact sheet (G.726 / G.728 / G.729 lines).
Every number printed in the HTML must appear in this script's output.
Run: "C:\\Users\\ankit\\OneDrive\\Desktop\\Coding\\DSA-Tracker\\venv\\Scripts\\python.exe" rates_delay.py
"""
from fractions import Fraction as F
import math

FS = 8000                       # sampling rate, Hz (8 kHz telephone speech)
SAMPLE_MS = F(1000, FS)         # 1/8000 s = 0.125 ms

print("== sample period ==")
print("one sample =", float(SAMPLE_MS), "ms")
assert SAMPLE_MS == F(1, 8)     # 0.125 ms

# ---------- 4.10 / 4.13: G.728 LD-CELP ----------
VEC = 5                                        # vector size, samples
vec_ms = VEC * SAMPLE_MS                       # 0.625 ms
vec_per_s = F(FS, VEC)                         # 1600 vectors / s
shape_bits, gain_bits = 7, 3                   # 7-bit shape + 3-bit gain (1 sign + 2 magnitude)
bits_vec = shape_bits + gain_bits              # 10 bits
rate_728 = bits_vec * vec_per_s                # bits/s
upd_vec = 4                                    # backward LPC update every 4 vectors
upd_samples = upd_vec * VEC                    # 20 samples
upd_ms = upd_samples * SAMPLE_MS               # 2.5 ms
print("\n== G.728 ==")
print("vector duration =", float(vec_ms), "ms;  vectors/s =", vec_per_s)
print("bits per vector =", bits_vec, "=", shape_bits, "+", gain_bits)
print("rate =", rate_728, "bit/s =", float(rate_728) / 1000, "kbps")
print("shape codebook entries = 2^7 =", 2 ** shape_bits)
print("gain levels = 2 sign x 4 magnitudes =", 2 * 2 ** 2, "(3 bits)")
print("LPC update interval =", upd_samples, "samples =", float(upd_ms), "ms")
print("LPC updates per second =", F(FS, upd_samples))
assert vec_ms == F(5, 8) and rate_728 == 16000 and upd_ms == F(5, 2)
assert bits_vec == 10 and 2 ** shape_bits == 128

# ---------- 4.12: G.726 ADPCM ----------
print("\n== G.726 ==")
for bits in (5, 4, 3, 2):
    rate = bits * FS
    print(f"{bits} bits/sample -> {rate / 1000:.0f} kbps   (vs 64 kbps PCM: ratio {64000 / rate:.3f} : 1)")
assert [b * FS // 1000 for b in (5, 4, 3, 2)] == [40, 32, 24, 16]
print("G.726 delay = 1 sample =", float(SAMPLE_MS), "ms")
print("PCM samples in 1 s =", FS, "; 32 kbps stream = 4 bits x", FS, "=", 4 * FS, "bit/s")

# ---------- 4.14: G.729 CS-ACELP ----------
print("\n== G.729 frame, subframe, delay ==")
frame_ms = 10
frame_samples = frame_ms * FS // 1000       # 80
sub_samples = frame_samples // 2            # 40 = 5 ms
look_ms = 5
look_samples = look_ms * FS // 1000         # 40
delay_ms = frame_ms + look_ms               # 15 ms algorithmic delay
print("frame =", frame_samples, "samples; subframe =", sub_samples, "samples = 5 ms; look-ahead =",
      look_samples, "samples; algorithmic delay =", delay_ms, "ms =", (frame_samples + look_samples), "samples")
assert frame_samples == 80 and sub_samples == 40 and delay_ms == 15

# 80-bit allocation (fact sheet). Items: (name, bits)
ALLOC = [
    ("LSP quantizer L0 1 + L1 7 + L2 5 + L3 5", 1 + 7 + 5 + 5),
    ("Pitch delay P1 (subframe 1)", 8),
    ("Parity P0", 1),
    ("Pitch delay P2 (subframe 2, relative)", 5),
    ("Subframe 1 fixed codebook C1 13 + signs S1 4", 13 + 4),
    ("Subframe 2 fixed codebook C2 13 + signs S2 4", 13 + 4),
    ("Subframe 1 gains GA1 3 + GB1 4", 3 + 4),
    ("Subframe 2 gains GA2 3 + GB2 4", 3 + 4),
]
print("\n== G.729 bit allocation per 10 ms frame ==")
for name, b in ALLOC:
    print(f"{b:3d}  {name}")
total = sum(b for _, b in ALLOC)
print("total =", total, "bits")
rate_729 = total * F(1000, frame_ms)
print("rate =", total, "bits /", frame_ms, "ms =", rate_729, "bit/s =", float(rate_729) / 1000, "kbps")
assert total == 80 and rate_729 == 8000
assert 1 + 7 + 5 + 5 == 18

# pitch P1: 8 bits -> 256 lag codes
frac_count = (F(84) + F(2, 3) - (F(19) + F(1, 3))) * 3 + 1      # 1/3-sample steps, inclusive
int_count = 143 - 85 + 1
print("\nP1 lag codes: fractional 19 1/3..84 2/3 at 1/3 steps =", frac_count,
      "; integer 85..143 =", int_count, "; total =", frac_count + int_count, "= 2^8 =", 2 ** 8)
assert frac_count + int_count == 256

# P2: 5 bits relative
print("P2 codes = 2^5 =", 2 ** 5, "; saving vs P1 (8 bits) = ", 8 - 5, "bits per frame")

# ---------- 4.11: ACELP algebraic codebook ----------
N_SUB = 40
TRACKS = {
    "i0": [p for p in range(0, 40, 5)],               # 0,5,...,35
    "i1": [p for p in range(1, 40, 5)],               # 1,6,...,36
    "i2": [p for p in range(2, 40, 5)],               # 2,7,...,37
    "i3": [p for p in range(3, 40, 5)] + [p for p in range(4, 40, 5)],   # 3,8,...,38 and 4,9,...,39
}
print("\n== ACELP tracks ==")
for k, v in TRACKS.items():
    print(k, len(v), "positions", v)
pos_bits = {"i0": 3, "i1": 3, "i2": 3, "i3": 4}     # 8, 8, 8, 16 choices
for k, v in TRACKS.items():
    assert 2 ** pos_bits[k] == len(v), k
pos_total = sum(pos_bits.values())
sign_total = 4
print("position bits =", pos_total, "; sign bits =", sign_total, "; bits per subframe =", pos_total + sign_total)
combos = 1
for v in TRACKS.values():
    combos *= len(v)
print("position combinations =", combos, "= 2^", math.log2(combos), "; with signs = 2^", pos_total + sign_total,
      "=", 2 ** (pos_total + sign_total))
assert pos_total + sign_total == 17 and 2 * 17 == 34      # 34 bits per frame = C1+S1 + C2+S2 = 17 + 17

# worked codevector: 4 pulses, one per track
pulses = {"i0": (10, +1), "i1": (16, -1), "i2": (22, +1), "i3": (38, -1)}
c = [0] * N_SUB
for k, (pos, sign) in pulses.items():
    assert pos in TRACKS[k], (k, pos)
    c[pos] = sign
print("\nnonzero codevector entries:", [(i, v) for i, v in enumerate(c) if v != 0])
print("sum of |c| =", sum(abs(x) for x in c), "(4 pulses of amplitude 1)")

# index bits for the example: position index within set + extra bit for i3 set
def idx_bits(track, pos):
    base = TRACKS[track]
    k = base.index(pos) if track != "i3" else None
    return k

ix = {}
ix["i0"] = format(TRACKS["i0"].index(10), "03b")
ix["i1"] = format(TRACKS["i1"].index(16), "03b")
ix["i2"] = format(TRACKS["i2"].index(22), "03b")
set_bit = "0" if 38 in [p for p in range(3, 40, 5)] else "1"
ix["i3"] = set_bit + format([p for p in range(3, 40, 5)].index(38), "03b")
signs = "".join("0" if s > 0 else "1" for _, s in pulses.values())
pos_field = ix["i0"] + ix["i1"] + ix["i2"] + ix["i3"]
print("position fields:", ix, "->", pos_field, f"({len(pos_field)} bits)")
print("sign field (0 = +1, 1 = -1):", signs, f"({len(signs)} bits)")
print("17-bit word:", pos_field + signs, f"({len(pos_field + signs)} bits)")
assert len(pos_field) == 13 and len(signs) == 4

# ---------- 4.10: LD-CELP delay budget (illustrative) ----------
print("\n== delay comparison ==")
print("G.729 algorithmic delay =", delay_ms, "ms; G.728 algorithmic delay =", float(vec_ms), "ms;",
      "G.726 delay =", float(SAMPLE_MS), "ms")
print("G.728 delay / G.729 delay =", float(vec_ms / delay_ms))
