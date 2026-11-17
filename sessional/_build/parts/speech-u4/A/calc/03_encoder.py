# Topic 4.3: FS-1016 bit rate and a toy search-cost count (B = 4 is a toy size, not the real codebook)
bits_frame, frame_s = 144, 0.030
rate = bits_frame / frame_s
print("rate =", bits_frame, "/", frame_s, "=", round(rate, 1), "bps =", round(rate / 1000, 1), "kbps")
print("bits per subframe (average) =", bits_frame / 4, " subframe length =", round(frame_s / 4 * 1000, 1), "ms")
B = 4                      # toy: fixed codebook with 2^B entries
entries = 2 ** B
subframes = 4
print("toy codebook entries =", entries, " candidate evaluations per frame =", entries * subframes)
print("vs. one 2^B-entry codebook searched once per frame instead of per subframe =", entries)
