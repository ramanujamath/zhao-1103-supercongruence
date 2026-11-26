# Ramanujan's 1103 supercongruence modulo p⁴

This repository holds the paper *Ramanujan's 1103 supercongruence modulo fourth powers of primes* and the code that checks its results.

## The result

For every prime p > 11,

Σ_{n=0}^{p−1} (26390n + 1103) (4n)! / ((n!)⁴ 396⁴ⁿ) ≡ 1103 χ₋₈(p) p − (5/1089) p³ L(3 − p, χ₋₈) (mod p⁴),

where χ₋₈ is the primitive quadratic character modulo 8. Zudilin conjectured this congruence modulo p³. Y. Zhao proposed the refinement modulo p⁴ in 2018.

## Method

- **Frobenius matrix.** A deformation of the truncated hypergeometric series gives the full Frobenius matrix of the symmetric-square equation over an integral overconvergent ring.
- **Complex multiplication.** At z = 396⁻⁴ the curve has CM by ℤ[√−58], and this selects the weight 26390n + 1103. Using the full matrix, instead of a quotient by the truncated period, covers supersingular primes as well. At those primes the truncated period vanishes modulo p.
- **Eisenstein class.** The p³ correction is identified with a CM specialization of a weight-four Eisenstein class.
- **Global comparison.** Complex regulators and Borel's theorem identify the resulting class in K₃(ℚ(√29, √−2)) with a cyclotomic Bloch class.
- **Finite endpoint.** The syntomic regulator reduces to finite dilogarithms at 8th roots of unity, which give L(3 − p, χ₋₈) modulo p.
- **Exceptional primes.** p = 13 and p = 29 are checked by exact computation.

## Contents

| Path | What it is |
| --- | --- |
| `paper/main.tex`, `paper/main.pdf` | Revised manuscript |
| `verification/check_congruences.py` | Theorem 1.1 mod p⁴, Props. 3.3 and 6.1, the supersingular dichotomy |
| `verification/check_identities.py` | q-expansion identities, the CM point and its Fricke image, the L-value identity (5.4), the J-matrix relation (2.16) |
| `verification/check_appendix_and_endpoint.py` | Appendix A (p = 13, 29), Lemma 5.2, the constant 4704480 |
| `REVISION_NOTES.md` | Review comments, how each was handled, and what is still open |

The scripts are plain Python 3 with no dependencies, and they use exact integer arithmetic. L(3 − p, χ₋₈) mod p is computed from generalized Bernoulli numbers, independently of the formulas in the paper.

## Running

```
cd verification
python3 check_congruences.py 13 400
python3 check_identities.py
python3 check_appendix_and_endpoint.py
```

To build the paper:

```
cd paper && latexmk -pdf main.tex
```

## Status

The theorem and every explicit intermediate congruence have been verified numerically for all primes up to 397. A few items are still marked `% AUTHOR-CHECK` in the source: one sign in Lemma 3.2, three reference locators, and the constants in one estimate. `REVISION_NOTES.md` lists them.
