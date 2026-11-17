"""All numbers for daav-u3-A (topics 01-06). Run with the DSA-Tracker venv python."""
import math

# 06 - ADC resolution, 0-5 V, 10-bit
V_FS = 5.0
N_BITS = 10
levels = 2 ** N_BITS
lsb = V_FS / levels
print("ADC 0-5 V 10-bit")
print("  levels 2^10 =", levels)
print("  LSB = 5/1024 V =", lsb, "V =", round(lsb * 1000, 3), "mV")
print("  max quantization error +-1/2 LSB =", lsb / 2, "V =", round(lsb / 2 * 1000, 3), "mV")
for vin in (2.5, 3.3):
    code = math.floor(vin / lsb)
    print(f"  Vin = {vin} V -> code = floor({vin}/{lsb:.8f}) = floor({vin / lsb:.3f}) = {code}, binary {code:010b}")
    print(f"    reconstructed = {code} x LSB = {code * lsb:.4f} V, error = {vin - code * lsb:.4f} V")

# sampling rate for a 1 kHz tone
f_sig = 1000.0
print("\nSampling a 1 kHz tone")
print("  Nyquist minimum fs >= 2 f =", 2 * f_sig, "Hz")
for fs in (2000.0, 8000.0, 10000.0):
    print(f"  fs = {fs:.0f} Hz -> samples per cycle = {fs / f_sig:.1f}, sample interval = {1e6 / fs:.1f} us")

# real-time deadline at 10 kS/s
fs = 10000.0
print("\nReal-time deadline at 10 kS/s: period =", 1e6 / fs, "us per sample")

# multi-channel data rate
channels, rate, bits = 8, 1000.0, 12
bps = channels * rate * bits
print("\n8 channels x 1000 samples/s x 12 bits")
print("  bit rate =", bps, "bit/s =", bps / 1000, "kbit/s")
print("  byte rate =", bps / 8, "B/s =", bps / 8 / 1000, "kB/s")
print("  per hour =", bps / 8 * 3600 / 1e6, "MB (decimal, no headers or timestamps)")

# multiplexed ADC throughput
adc_rate = 100000.0
mux_channels = 8
print("\nMultiplexed ADC: 100 kS/s shared by 8 channels")
print("  per-channel rate =", adc_rate / mux_channels, "S/s =", adc_rate / mux_channels / 1000, "kS/s")
print("  per-channel period =", mux_channels / adc_rate * 1e6, "us between two samples of the same channel")

# 01 - minimum sampling rate for a 2 kHz maximum frequency, and a 10 kS/s choice
f_max = 2000.0
print("\nNyquist minimum for f_max = 2 kHz:", 2 * f_max, "Hz =", 2 * f_max / 1000, "kS/s")

# 02 - sensitivity example (illustrative numbers): 0 V at 0 C, 1.0 V at 100 C
dv, dt = 1.0, 100.0
print("\nSensitivity example: dV/dT =", dv, "V /", dt, "C =", dv / dt, "V/C =", dv / dt * 1000, "mV/C")

# 03 - Pt100 at 100 C: R = R0 (1 + alpha T), R0 = 100 ohm, alpha = 0.00385 /C
R0, alpha, T = 100.0, 0.00385, 100.0
print("Pt100 at 100 C: R =", R0 * (1 + alpha * T), "ohm")

# 06 - rounding converter for 3.3 V (code 675.84 rounds to 676)
code_round = round(3.3 / lsb)
print("\nRounding ADC, 3.3 V: code =", code_round, "-> value =", round(code_round * lsb, 4),
      "V, error =", round(3.3 - code_round * lsb, 4), "V =", round((3.3 - code_round * lsb) * 1000, 2), "mV")
print("Truncation error (675) =", round((3.3 - 675 * lsb) * 1000, 2), "mV; LSB =", round(lsb * 1000, 3), "mV")
