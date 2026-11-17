# Numbers for 4.8 (3-job chain), 4.9 (reduce start rule), 4.10 (classic waves).
import math
from collections import defaultdict

# Job 1: word count on the three lines (same input as Fig 1.18)
lines = ["deer bear river", "car car river", "deer car bear"]
counts = defaultdict(int)
for l in lines:
    for w in l.split():
        counts[w] += 1
print("Job 1 output:", sorted(counts.items()))

# Job 2: invert to (count, word); shuffle sorts by key (count), ascending by default
inv = sorted((c, w) for w, c in counts.items())
groups = defaultdict(list)
for c, w in inv:
    groups[c].append(w)
print("Job 2 reduce input (key ascending):", dict(sorted(groups.items())))
print("Job 2 output lines:", [(c, w) for c in sorted(groups) for w in sorted(groups[c])])

# Job 3: map-only filter, keep count > 2
out3 = [(w, c) for w, c in sorted(counts.items()) if c > 2]
print("Job 3 (count > 2) output:", out3)

# 4.9: reduce tasks requested after 5 percent of map tasks finish
maps = 200
print("5 percent of 200 maps =", 0.05 * maps, "-> reduce requests after", math.ceil(0.05 * maps), "maps finish")

# 4.10: classic waves (hypothetical cluster)
nodes, map_slots, splits = 10, 2, 100
concurrent = nodes * map_slots
print("concurrent map slots:", concurrent, "waves:", math.ceil(splits / concurrent))
