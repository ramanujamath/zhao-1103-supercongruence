# Revision notes

This revision of the manuscript responds to an independent pre-submission review. Each review comment is listed below with what changed in `paper/main.tex` and whether the point is settled.

Status key:
- **Done**: fully addressed in the text.
- **Expanded, check**: the argument was written out in more detail, and the author still needs to confirm it. These places are marked `% AUTHOR-CHECK` in the LaTeX source.
- **Open**: needs new mathematics or a reference that the revision does not supply.

## Numerical verification (unchanged results)

Every explicit congruence in the paper was recomputed in exact arithmetic, independently of the paper's formulas, using the scripts in `verification/`:

| Claim | Range | Result |
| --- | --- | --- |
| Theorem 1.1 mod p⁴ | all primes 13 ≤ p ≤ 397 | holds |
| `W g0(z) = 0`, `D_{2,p} = 0` (Prop. 3.3) | 17 ≤ p ≤ 397, p ≠ 29 | holds |
| `D_{3,p}/a(z) = 4704480 L(3−p, χ)` (Prop. 6.1) | 17 ≤ p ≤ 397, p ≠ 29 | holds |
| `g0(z) ≡ 0` exactly when (−58/p) = −1 (Remark 6.2) | same | holds |
| Lemma 5.2, eq. (5.5) | 17 ≤ p ≤ 300 | holds |
| Appendix A table, L(−10) ≡ 9 (mod 13), L(−26) ≡ 18 (mod 29) | p = 13, 29 | holds |
| M₄ = F₀²s, dt/t = F₀ s dq/q | to O(q¹⁴) | exact |
| s(τ₀) = s_z, s(−1/(2τ₀)) = −s_z | floating point | 15 digits |
| L(2, χ₂₉) = 12π²/(29√29), rD(τ₀) = 12 L(2, χ₋₈) | direct sums | 7 digits |
| (2.16) and the det Φ formula | exact | holds |

## Major comments

| # | Comment | Change | Status |
| --- | --- | --- | --- |
| 1 | Prop. 4.2: which syntomic theory; validity of [BK, Prop. A.16] for the lift t ↦ tᵖ on a region containing the supersingular discs; uniqueness argument; normalization −1/(2N²) | The proof is split into Setting / Existence / No coboundaries / Uniqueness. It names the theory, states independence of the lift, and adds the argument that F⁰ = 0 rules out coboundaries. | Expanded, check. The reference for lift independence and the derivation of −1/(2N²) from [KLZ] are still **open**. |
| 2 | Lemma 4.3: [BdJ, Lemma 4.10] is for constant coefficients; sign and direction conventions | The mapping-cone representative (4.10) is displayed, and agreement of the transport direction with (3.11) is stated. | **Open**: needs the mapping-cone computation with coefficients, or a reference. |
| 3 | Prop. 6.1: syntomic pushforward compatibility; place of H above p; matching of √29, √−2 with the complex embedding; Fr(u) = χ(p)u | The b_α computation is now explicit, line by line. | **Open**: items (i)–(iii) are listed in an AUTHOR-CHECK comment. |
| 4 | Lemma 3.2: descent character too compressed | The proof is split into four steps. The Galois action is worked through case by case on the four elements of Gal(H/Q). The Frobenius step cites Katz–Messing and treats the inert case explicitly. The derivation of δ_CM = −B/A is written out. | Expanded, check (in particular the (−1, 1) case). |
| 5 | Lemma 3.1: extension from the formal cusp | Replaced by a uniqueness argument: horizontal endomorphisms of the irreducible Sym² isocrystal are scalars, and the scalar is fixed at the cusp. | Expanded, check. A reference for the rigid/algebraic comparison is still needed. |
| 6 | Prop. 5.1: other embeddings | Now proved: h(−1/(2τ)) = 2⁻¹²/h(τ), hence s ↦ −s and t ↦ t under Fricke (§3.1), and T_s = ker η_s. | Analytic part **done**. The motivic identification at the conjugate embedding is **expanded, check**. |
| 7 | Overconvergence estimates in §2 | An explicit valuation-versus-pole-order estimate was added to the proof of Prop. 2.2. | Expanded, check (constants). |
| 8 | Normalization ledger | New Appendix B traces every constant from (4.5) to 4704480, with literature-imported constants starred. | **Done**. Starred entries still need independent confirmation. |
| 9 | Relation to Beukers–Vlasenko [BV-zeta] | The introduction was reworded neutrally. | **Open**: the author must say precisely what [BV-zeta] already gives. |

## Minor comments

| # | Comment | Change | Status |
| --- | --- | --- | --- |
| 1 | Lemma 5.2 cited lemma numbers in the GSWZ preprint | Replaced by a self-contained derivation from Coleman's limit formula. The preprint citation is removed; [Bes] is kept as "compare", and [Col] is added. | **Done** (add the locator in [Col]). |
| 2 | Lemma 2.1 expansion | The r = 1, 2 computation is shown. The text notes that the sharp bound ν(r) is needed for r = 4, 5, 6. | **Done** |
| 3 | Notation clashes | Taylor transport: T → 𝒯. Row vector v → **c**. Arithmetic Frobenius σ → Fr. Basis vectors u₀, u₂ → **f**₀, **f**₂. h⁽³⁾ → λ₃. Row (B, A, 0) → **b**₀. | **Done** |
| 4 | "W g0(z) = 0" means in F_p | Stated. | **Done** |
| 5 | Supersingular dichotomy | New subsection in the introduction and Remark 6.2. | **Done** |
| 6 | Why Y_j, j ≤ 2, solve D₀Y = 0 | One sentence added. | **Done** |
| 7 | Reproducibility | `verification/` scripts. The data availability statement points here. | **Done** |
| 8 | Reference locators | Unchanged. The author should double-check the locators in [BK], [BBdJR], [BdJ], [KLZ]. | **Open** |
| 9 | Affiliation mismatch (manuscript vs. submission system) | AUTHOR-CHECK comment added. | **Open** |
| 10 | Prop. 2.2 "arbitrary lift of R_p" | The reason (the p³ factor) is now stated. | **Done** |
