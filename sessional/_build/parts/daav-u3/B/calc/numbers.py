# DAAV U3-B numericals (group B). Every number used in the topic files comes from here.
import math

print("== 3.7 Differential amplifier")
R1, R2 = 10e3, 100e3          # matched pair: R3=R1, R4=R2
V1, V2 = 1.00, 1.25
Vo = (R2 / R1) * (V2 - V1)
print("gain R2/R1 =", R2 / R1, " Vo =", round(Vo, 4), "V")
Ad, Ac = 1000.0, 0.01
CMRR = Ad / Ac
print("CMRR =", CMRR, " dB =", round(20 * math.log10(CMRR), 2))
print("common mode Vcm =", (V1 + V2) / 2)

print("== 3.7 Instrumentation amplifier")
Rg, R1i, R2i, R3i = 1e3, 12e3, 10e3, 100e3
stage1 = 1 + 2 * R1i / Rg
stage2 = R3i / R2i
G = stage1 * stage2
print("stage1 =", stage1, " stage2 =", stage2, " G =", G)
print("with Rg = 2 kohm: G =", (1 + 2 * R1i / 2e3) * stage2)
Vbridge = 0.020
print("Vo for 20 mV input =", Vbridge * G, "V")
print("gain needed for 20 mV -> 5 V =", 5 / Vbridge)

print("== bridge (strain gauge)")
Vex, GF, eps = 5.0, 2.0, 2000e-6
Vo_full = Vex * GF * eps
Vo_quarter = Vex / 4 * GF * eps
print("full bridge Vo =", Vo_full * 1e3, "mV ; quarter bridge Vo =", Vo_quarter * 1e3, "mV")
print("gain for quarter bridge to 5 V:", 5 / Vo_quarter)

print("== 3.8 ADC")
for n, vfs in ((10, 5.0), (12, 5.0), (4, 5.0), (8, 5.0)):
    lsb = vfs / 2 ** n
    print(f"n={n} LSB={lsb*1e3:.4f} mV  half-LSB={lsb/2*1e3:.4f} mV  levels={2**n}")
lsb10 = 5.0 / 1024
Vin = 3.3
code = round(Vin / lsb10)
Vq = code * lsb10
print("10-bit, Vin=3.3: code =", code, " Vq =", round(Vq, 5), " error =", round((Vin - Vq) * 1e3, 3), "mV")
print("binary of code:", format(code, "010b"))
print("flash comparators 3-bit:", 2**3 - 1, " 8-bit:", 2**8 - 1)
# sampling
fmax = 1000.0
print("Nyquist min fs =", 2 * fmax, " chosen fs = 10 kHz, samples per cycle =", 10000 / fmax, " interval us =", 1e6 / 10000)
# SAR 4-bit, Vfs=5, Vin=3.3
Vfs, nb = 5.0, 4
w = [Vfs / 2 ** (i + 1) for i in range(nb)]   # 2.5, 1.25, 0.625, 0.3125
bits, trial_log, acc = [], [], 0.0
for i, wt in enumerate(w):
    trial = acc + wt
    keep = trial <= Vin
    if keep:
        acc = trial
    bits.append(1 if keep else 0)
    trial_log.append((i + 1, round(trial, 4), keep))
print("SAR weights:", w)
print("SAR trials (step, trial V, kept):", trial_log)
print("SAR code:", "".join(map(str, bits)), "=", int("".join(map(str, bits)), 2), " V =", round(acc, 4))
# counter (ramp) 8-bit, Vfs 5, Vin 3.3
lsb8 = 5.0 / 256
k = math.ceil(Vin / lsb8)
print("counter 8-bit: LSB =", round(lsb8 * 1e3, 4), "mV ; count =", k, " DAC at count =", round(k * lsb8, 4), " previous =", round((k - 1) * lsb8, 4))
# dual slope
t1, Vref, Vin_ds = 1000, 2.5, 0.9
t2 = Vin_ds * t1 / Vref
print("dual slope: t2 =", t2, " Vin = Vref*t2/t1 =", Vref * t2 / t1)

print("== 3.9 Sample and hold")
C, Ileak = 0.1e-6, 2e-9
droop_rate = Ileak / C
print("dV/dt =", droop_rate, "V/s =", droop_rate * 1e3, "mV/s")
hold = 10e-3
print("droop in 10 ms =", droop_rate * hold * 1e3, "mV")
lsb12 = 5.0 / 4096
print("12-bit LSB =", round(lsb12 * 1e3, 4), "mV ; half =", round(lsb12 / 2 * 1e3, 4), "mV")
tmax = (lsb12 / 2) * C / Ileak
print("max hold for droop <= half LSB =", round(tmax * 1e3, 3), "ms")
Ileak2 = 10e-9
print("with 10 nA: droop in 10 ms =", round(Ileak2 / C * hold * 1e3, 3), "mV")
print("SAR conversion 12 cycles at 1 MHz =", 12 / 1e6 * 1e6, "us")

print("== 3.10 Pressure system design")
bar_fs = 10.0
Vbr_fs = 0.020
G_ia = 250
Vout_fs = Vbr_fs * G_ia
print("FS output =", Vout_fs, "V")
for p in (3.0, 5.0, 10.0):
    Vb = Vbr_fs * p / bar_fs
    Vo_ia = Vb * G_ia
    code_p = round(Vo_ia / (5.0 / 4096))
    print(f"p={p} bar bridge={Vb*1e3:.1f} mV  Vo={Vo_ia:.3f} V  code={code_p}  check={code_p*5/4096:.5f} V")
print("1 LSB in bar =", bar_fs / 4096, "bar =", round(bar_fs / 4096 * 1000, 3), "mbar")
print("bridge mV per bar =", Vbr_fs / bar_fs * 1e3)
fmax_p = 20.0
print("pressure: min fs = ", 2 * fmax_p, " chosen 200 Hz")
print("G for IA: Rg=1k R1=12k R2=10k R3=100k ->", G_ia)

print("== 3.11 Temperature system design")
R0, alpha = 100.0, 0.00385
for T in (0, 50, 100):
    print("Pt100 at", T, "C =", round(R0 * (1 + alpha * T), 3), "ohm")
print("Pt100 slope near 0 C =", R0 * alpha, "ohm/C")
lm35_mV = 10.0
for T in (25, 100):
    V = lm35_mV * T
    c10 = round(V / (5000 / 1024))
    Vq10 = c10 * 5000 / 1024
    print(f"LM35 at {T} C = {V} mV ; 10-bit code = {c10} (Vq = {Vq10:.3f} mV, reading = {Vq10/lm35_mV:.2f} C)")
print("10-bit LSB in C =", round((5000 / 1024) / lm35_mV, 4))
print("TC type K, 25 C cold junction uncompensated: error ~", 25 * 41e-6 * 1e3, "mV ~ 25 C")

print("== 3.12 Data logger storage")
rec = 4 * 2 + 4
per_day = 24 * 60
print("record bytes =", rec, " bytes/day =", rec * per_day)
mem = 2 ** 20
recs = mem // rec
print("records in 1 MB =", recs, " days =", round(recs / per_day, 2))
