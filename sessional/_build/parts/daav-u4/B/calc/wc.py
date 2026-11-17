# Word count with combiner + partitioner (2 reducers), and mean-of-means check.
from collections import defaultdict

lines = {"M1": "deer bear river", "M2": "car car river", "M3": "deer car bear"}

def java_string_hash(s):
    h = 0
    for ch in s:
        h = (31 * h + ord(ch)) & 0xFFFFFFFF
    return h - (1 << 32) if h >= (1 << 31) else h

def hadoop_text_hash(s):
    # WritableComparator.hashBytes: h starts at 1, h = 31*h + byte (signed byte)
    h = 1
    for b in s.encode("utf-8"):
        h = (31 * h + b) & 0xFFFFFFFF
    return h - (1 << 32) if h >= (1 << 31) else h

R = 2
words = sorted({w for l in lines.values() for w in l.split()})
print("keys:", words)
for w in words:
    jh = java_string_hash(w)
    th = hadoop_text_hash(w)
    print(f"{w:6s} String.hashCode={jh:>12d} part={((jh & 0x7fffffff) % R)} | Text hash={th:>12d} part={((th & 0x7fffffff) % R)}")

print()
total_before = 0
combined = {}
for m, text in lines.items():
    emitted = [(w, 1) for w in text.split()]
    total_before += len(emitted)
    agg = defaultdict(int)
    for w, v in emitted:
        agg[w] += v
    combined[m] = dict(agg)
    print(m, "map out:", emitted)
    print(m, "after combiner:", sorted(agg.items()), "pairs:", len(agg))
print("pairs before combiner:", total_before, "after:", sum(len(v) for v in combined.values()))

shuf = defaultdict(list)
for m in combined:
    for w, v in sorted(combined[m].items()):
        shuf[w].append(v)
print("reducer input with combiner:", {k: shuf[k] for k in sorted(shuf)})
print("reducer output:", {k: sum(shuf[k]) for k in sorted(shuf)})

# no-combiner reducer input for comparison
raw = defaultdict(list)
for text in lines.values():
    for w in text.split():
        raw[w].append(1)
print("reducer input without combiner:", {k: raw[k] for k in sorted(raw)})

# mean of means pitfall
g1, g2 = [2, 4], [6]
print("mean of means:", (sum(g1)/len(g1) + sum(g2)/len(g2)) / 2, " true mean:", sum(g1+g2)/len(g1+g2))
# (sum, count) combiner gives the right answer
s = sum(g1) + sum(g2); c = len(g1) + len(g2)
print("sum/count combiner result:", s / c)

# Twitter claim check in the class notes: 500 million tweets per day
print("500e6 tweets/day per second:", 500_000_000 / 86400)
