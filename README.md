# Erdős Problem #256 — explicit upper bounds for f(7) through f(12)

> **Correction / citation update (2026-12-26).** Novelty is **not established** (submission z0kd85). Before calling these bounds new, they must be compared with the literature on norms of pure products. All novelty wording below is softened/withdrawn: these are explicit bounds whose priority relative to that literature is unchecked. This correction supersedes any contrary novelty, priority, sharpness or wording claim anywhere below in this package. Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes. AI disclosure: prepared with Muse Spark 1.3; David Balsa did not personally check this work. No peer review. Finite partial result only — not a complete solution and not prize-eligible.


Outcome class: **PARTIAL (finite)**. This is not a complete solution of
Erdős Problem #256 and is not prize-eligible (the problem carries no prize
in the sources checked). Nothing here estimates the growth of f(n).

## Statement (erdosproblems.com/256, checked 2026-12-25)

Let n ≥ 1 and f(n) be maximal such that for any integers
1 ≤ a_1 ≤ … ≤ a_n we have

  max_{|z|=1} |∏_i (1 − z^{a_i})| ≥ f(n).

Estimate f(n) — in particular, is it true that there exists c > 0 with
log f(n) ≫ n^c? (The specific question is answered no by Belov–Konyagin:
log f(n) ≪ (log n)^4; estimating f(n) remains open.)

Write M(a) = max_{|z|=1} ∏_i |1 − z^{a_i}|, so f(n) = inf_a M(a).

## Result

Explicit tuples give the rigorous upper bounds

| n | tuple a | bound |
|---|---------|-------|
| 7 | (1,5,6,7,8,11,13) | f(7) ≤ 10.297419 |
| 8 | (2,3,5,8,11,13,14,18) | f(8) ≤ 10.517365 |
| 9 | (1,2,3,5,7,8,9,11,13) | f(9) ≤ 12.799100 |
| 10 | (1,1,2,3,4,5,7,9,11,13) | f(10) ≤ 14.359846 |
| 11 | (1,2,3,4,5,7,9,11,13,17,30) | f(11) ≤ 17.367413 |
| 12 | (2,3,5,7,8,9,11,13,16,19,24,29) | f(12) ≤ 21.069193 |

The tuples were found by exhaustive search over subsets of {1,…,24}
containing 1 (n=7,8), subsets of {1,…,20} containing 1 (n=9,10), followed
by local-search mutation with entries up to 200 (repetitions allowed);
the n=8, n=10, n=11 and n=12 winners came from the mutation stage. No optimality is
claimed for any tuple.

## Rigorous certification

For a tuple a, g(t) = ∏_i |1 − e^{i a_i t}|² = ∏_i (2 − 2cos(a_i t)) is a
trigonometric polynomial whose Fourier coefficients are exact integers
(convolution of the factors 2 − z^{a_i} − z^{−a_i}). Hence
|g′(t)| ≤ Σ_k |k c_k| =: L exactly. Evaluating g on a grid of
N = 2^20 points (spacing 2π/N) gives max g ≤ gridmax + Lπ/N, plus a
generous float-error margin; f(n) ≤ √(that). `verify256.py` does this
and writes `results.json`.

Controls inside `verify256.py` (all reproduced tightly): the known exact
values f(4) = M(1,3,4,7) = 5.6930162165… and
f(5) = M(1,3,4,5,7) = 7.9513875945… (erdosproblemaday submissions
ffcxdj, tvs2we, verified 2026-12-23), the recorded bound
f(6) ≤ M(1,4,5,9,13,14) < 7.58383 (tvs2we), and the Georgia Tech poster
bound f(7) ≤ M(1,2,3,4,5,7,19) ≈ 10.643 (Billsborough et al.).

`independent256.py` is a second, standard-library-only implementation by
a different route (direct complex product on an offset grid plus
golden-section refinement), with negative controls: the consecutive
tuples (1,…,n) exceed the claimed bounds by more than 1 for n=7..12.

## Novelty check (2026-12-25)

- erdosproblems.com/256: statement as above, no prize; growth open.
- erdosproblemaday: submissions ffcxdj (exact f(2),f(3),f(4)) and tvs2we
  (exact f(2)..f(5), corollary f(6) < 7.58383), both VERIFIED
  2026-12-23. No f(7)–f(12) bound found there.
- Billsborough–Lubinsky et al. Georgia Tech poster: computational upper
  bounds up to n=7, best f(7) ≤ 10.643 via (1,2,3,4,5,7,19). Our
  f(7) ≤ 10.297419 improves that recorded value.
- Web/OEIS/Zenodo searches (2026-12-25) for explicit f(7)–f(12) upper bounds or tuples found none; this is a search miss, not a
  proof of absence. If an earlier bound exists, this package should be
  relabelled an independent confirmation.

## How to check

    python3 verify256.py        # rigorous bounds + controls, writes results.json
    python3 independent256.py   # independent stdlib check + negative controls

Both were run clean-copy on 2026-12-25 and passed.

## Disclosure

Produced with AI assistance (Muse (Meta) Spark 1.3), including the
search, the certification argument and both checkers, with adversarial
controls as described. David Balsa authorized the work and did not
personally check the mathematics. Not peer reviewed.
