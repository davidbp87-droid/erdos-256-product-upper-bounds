#!/usr/bin/env python3
"""Rigorous upper bounds for Erdős #256 f(n), n=7..12, via explicit tuples.

For a tuple a, g(t)=prod_i |1-exp(i a_i t)|^2 = prod_i (2-2cos(a_i t))
is a trigonometric polynomial.  Its Fourier coefficients are exact integers
(convolution of (2 - z^{a_i} - z^{-a_i})), so |g'(t)| <= sum_k |k c_k| =: L.
On a grid of N points with spacing 2*pi/N, max g <= gridmax + L*pi/N.
A float safety margin is added.  f(n) <= sqrt(that bound).
Controls: known exact/upper values for n=4,5,6 must be reproduced.
"""
import json, math
import numpy as np

TUPLES = {
    7: (1, 5, 6, 7, 8, 11, 13),
    8: (2, 3, 5, 8, 11, 13, 14, 18),
    9: (1, 2, 3, 5, 7, 8, 9, 11, 13),
    10: (1, 1, 2, 3, 4, 5, 7, 9, 11, 13),
    11: (1, 2, 3, 4, 5, 7, 9, 11, 13, 17, 30),
    12: (2, 3, 5, 7, 8, 9, 11, 13, 16, 19, 24, 29),
}
CONTROLS = {  # (tuple, known M upper/exact value, tolerance)
    4: ((1, 3, 4, 7), 5.6930162165),
    5: ((1, 3, 4, 5, 7), 7.9513875945),
    6: ((1, 4, 5, 9, 13, 14), 7.58383),
    7: ((1, 2, 3, 4, 5, 7, 19), 10.643),  # Georgia Tech poster bound
}

def lipschitz(a):
    # exact integer Fourier coefficients of prod (2 - z^{a_i} - z^{-a_i})
    coeff = {0: 1}
    for ai in a:
        new = {}
        for k, v in coeff.items():
            new[k] = new.get(k, 0) + 2 * v
            new[k + ai] = new.get(k + ai, 0) - v
            new[k - ai] = new.get(k - ai, 0) - v
        coeff = new
    return sum(abs(k * v) for k, v in coeff.items()), coeff

def bound(a, N=1 << 20):
    t = np.linspace(0, 2 * np.pi, N, endpoint=False)
    g = np.ones(N)
    for ai in a:
        g *= 2 - 2 * np.cos(ai * t)
    gridmax = float(g.max())
    L, _ = lipschitz(a)
    # float error in gridmax: each factor <=4, relative error << 1e-12; margin generous
    gmax_bound = gridmax * (1 + 1e-9) + 1e-7 + L * math.pi / N
    return math.sqrt(gmax_bound), gridmax, L

def main():
    out = {}
    for n, (a, known) in sorted(CONTROLS.items()):
        b, gm, L = bound(a)
        print(f"control n={n} tuple={a} bound={b:.9f} known={known}")
        assert b < known + 0.002, (n, b, known)
        assert b > known - 0.01, (n, b, known)  # bound is tight, not vacuous
    for n, a in sorted(TUPLES.items()):
        b, gm, L = bound(a)
        rounded = math.ceil(b * 10**6) / 10**6
        out[str(n)] = {"tuple": list(a), "M_bound": b, "f_bound_rounded_up": rounded,
                       "grid_max_g": gm, "lipschitz_L": L}
        print(f"n={n} tuple={a} f({n}) <= {rounded:.6f}  (raw {b:.9f}, L={L})")
    with open("results.json", "w") as fh:
        json.dump(out, fh, indent=2, sort_keys=True)
    print("ALL CHECKS PASSED")

if __name__ == "__main__":
    main()
