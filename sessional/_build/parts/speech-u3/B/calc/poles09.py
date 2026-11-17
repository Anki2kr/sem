import numpy as np
# correct A(z) = 1 - 0.75 z^-1 + 0.25 z^-2  -> poles are roots of z^2 - 0.75 z + 0.25
print("correct poles:", np.roots([1, -0.75, 0.25]), "abs:", np.abs(np.roots([1, -0.75, 0.25])))
# notes sign: 1 + 0.75 z^-1 - 0.25 z^-2 -> poles are roots of z^2 + 0.75 z - 0.25
r = np.roots([1, 0.75, -0.25])
print("notes-sign poles:", r, "abs:", np.abs(r))
# decoder check: pre-emphasis alpha range comment only
print("G=sqrt(3.0)=", round(np.sqrt(3.0), 4))
print("GSM bitrate", 260 / 0.02, "LPC10 bitrate", 54 / 0.0225)
