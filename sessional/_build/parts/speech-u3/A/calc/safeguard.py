"""Stability safeguard example for quantized LSFs: clip to [gap, pi-gap], sort, enforce minimum gap."""
import math

def safeguard(q, gap):
    lo, hi = gap, math.pi - gap
    x = [min(max(v, lo), hi) for v in q]          # clip to range
    x.sort()                                      # restore order
    for i in range(1, len(x)):                    # enforce minimum spacing, left to right
        if x[i] < x[i - 1] + gap:
            x[i] = x[i - 1] + gap
    return x

if __name__ == "__main__":
    gap = 0.05
    q = [0.70, 0.69, 1.60, 3.20]
    print("clipped:", [round(min(max(v, gap), math.pi - gap), 4) for v in q])
    out = safeguard(q, gap)
    print("result:", [round(v, 4) for v in out])
    chain = [0.0] + out + [math.pi]
    print("strictly increasing inside (0,pi):", all(a < b for a, b in zip(chain, chain[1:])))
    print("min gap:", round(min(b - a for a, b in zip(out, out[1:])), 4))
    print("G.729 LSP bits:", 1 + 7 + 5 + 5, "rate kbps:", 18 / 0.010 / 1000)
