# Topic 4.1: recompute every arithmetic claim on the class slides (pages 2-3, 11, 18).
import math

# Page 3: 1 million binary problems, 1 minute each
mins = 1_000_000 * 1
days = mins / (60 * 24)
print("1) training days =", round(days, 2))                      # 694.44 -> slide "694 days"

# Page 3: 1 million models x 1 MB each (decimal units: 1 TB = 10^6 MB)
mb = 1_000_000 * 1
print("2) model size TB =", mb / 1_000_000)                      # 1.0

# Page 3: 1 million binary predictions x 10^-3 s
secs = 1_000_000 * 1e-3
print("3) prediction s =", secs, " min =", round(secs / 60, 2))  # 1000 s, 16.67 min

# Page 11: recommender, one user row costs m*k operations
m, k = 1_000_000_000, 500
ops = m * k
print("4) ops per user =", f"{ops:.1e}")                          # 5.0e11
print("   implied ops/s for >100 s =", f"{ops / 100:.1e}")        # 5.0e9 (slide does not state the rate)

# Page 11: all users, 1e9 users x 100 s
total_s = 1_000_000_000 * 100
years = total_s / (365.25 * 24 * 3600)
print("5) all users s =", f"{total_s:.1e}", " years =", round(years, 1))  # 3169.9

# Page 11: ratings memory, >100 billion observations -> >1200 GB
obs = 100_000_000_000
print("6) bytes per rating implied by 1200 GB =", 1200e9 / obs)  # 12 bytes

# Page 18: 2.5 exabytes per day
print("7) 2.5 EB =", f"{2.5e18:.1e}", "bytes")

# Page 16-17: n x n graph for label propagation (assumption: dense matrix, 8-byte floats)
for n in (1_000_000,):
    entries = n * n
    print("8) n =", n, "entries =", f"{entries:.1e}", "TB at 8 bytes =", entries * 8 / 1e12)
