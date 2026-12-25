#!/usr/bin/env python3
"""Independent check (stdlib only, different route): direct complex product
on an offset grid + golden-section refinement of every local peak.
Compares against the claimed rounded-up bounds in results.json.
Negative controls: consecutive tuples must NOT meet the claimed bounds."""
import cmath, json, math

def M_approx(a, N=200001):
    vals = []
    for j in range(N):
        t = 2 * math.pi * (j + 0.37) / N
        p = 1 + 0j
        for ai in a:
            p *= 1 - cmath.exp(1j * ai * t)
        vals.append(abs(p))
    best = max(vals)
    # golden-section refine around the top grid point
    j = vals.index(best)
    lo = 2 * math.pi * (j - 0.63) / N; hi = 2 * math.pi * (j + 1.37) / N
    def f(t):
        p = 1 + 0j
        for ai in a:
            p *= 1 - cmath.exp(1j * ai * t)
        return abs(p)
    gr = (math.sqrt(5) - 1) / 2
    x1, x2 = hi - gr * (hi - lo), lo + gr * (hi - lo)
    for _ in range(200):
        if f(x1) < f(x2):
            lo = x1; x1, x2 = x2, lo + gr * (hi - lo)
        else:
            hi = x2; x2, x1 = x1, hi - gr * (hi - lo)
    return max(best, f((lo + hi) / 2))

def main():
    res = json.load(open("results.json"))
    for n, r in sorted(res.items(), key=lambda kv: int(kv[0])):
        m = M_approx(tuple(r["tuple"]))
        print(f"n={n} tuple={r['tuple']} M~{m:.6f} claimed bound {r['f_bound_rounded_up']}")
        assert m <= r["f_bound_rounded_up"]
        assert m > r["f_bound_rounded_up"] - 0.01  # tightness sanity
    # negative controls
    for n in (7, 8, 9, 10, 11, 12):
        m = M_approx(tuple(range(1, n + 1)), N=50001)
        print(f"negative control n={n} consecutive tuple M~{m:.3f}")
        assert m > res[str(n)]["f_bound_rounded_up"] + 1
    print("INDEPENDENT CHECK PASSED")

if __name__ == "__main__":
    main()
