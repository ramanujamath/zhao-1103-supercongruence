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

Second pass (this revision): each cited locator was checked against the arXiv versions of [BK] (0707.3747), [KLZ] (1501.03289v2), [BBdJR] (0707.3682), [BdJ] (math/0110334v2) and [BV-zeta] (2302.09603v3).

| # | Comment | Change | Status |
| --- | --- | --- | --- |
| 1 | Prop. 4.2: syntomic theory, Frobenius lift on supersingular discs, uniqueness, the factor −1/(2N²) | [BK] Remark 2.5, Prop. 2.6 and Prop. 2.9 hold on the whole modular curve. Only the explicit formula, Thm. 5.11, is ordinary-only, and it is not used. [BK, Def. A.9] allows any overconvergent lift, and [BK, Prop. A.16] needs only F⁰ = 0; its uniqueness comes from the same F⁰ = 0 argument. The factor −1/(2N²) is now **derived** from [KLZ, Prop. 4.3.3, Remark 4.4.4], with N = 6 ≥ 5 as Thm. 4.1.1 requires. The same scaling reproduces the complex coefficient −¼F^an₀,₂ used in Prop. 5.1. F₄,ϕ = M₄/80 was checked by lattice summation. | **Done**, except one locator: independence of the lift with coefficients ([Bes00] is cited without a statement number). |
| 2 | Lemma 4.3: pullback with a lift that does not fix z | [BdJ, Lemma 4.10] is exactly this situation: the lift preserves the reduction of the point but not the point. Its proof subtracts the coboundary d(θ, 0), which works verbatim with coefficients. The computation is now written out, and it fixes the sign in (4.6). | **Done** |
| 3 | Prop. 6.1: pushforward, choice of place, Fr(u) | (i) The pushforward is for constant coefficients on E² → Spec H, and Gysin compatibility is cited to [CCM]. (ii) κs_z = (29·1820/9801)u, so √29 cancels. Both sides are u times p-adic integers, and u is the same element of H on both sides. (iii) Fr(u) = χ(p)u is shown consistent with Lemma 5.2 and Lemma 3.2. Also checked: the field convention of [BdJ, Def. 4.6] is (1 − φ*/qⁿ)⁻¹, as used. | (ii), (iii) **done**. (i) needs a statement number in [CCM]. |
| 4 | Lemma 3.2: descent character | Restructured. The CM decomposition over ℚ(√29) gives λ_p = χ(p)p when (29/p) = 1, and λ_p = ±p in general. The sign is now **proved** in Prop. 3.3. The eigenvector relation gives S_p ≡ λ_p·B (mod p³) without using the sign, and Chisholm–Deines–Long–Nebe–Swisher [CDLNS, Thm. 1] (d = 4, λ = 9801⁻²) give S_p ≡ sgn·(29/p)·Bp (mod p²), with sgn = (−58/p); together these force λ_p = χ(p)p. CDLNS excludes p = 1103, where a = A/B is not p-integral; that prime is settled by the direct computation S₁₁₀₃ ≡ −1103² (mod 1103³) (Appendix A). The descent-datum argument is kept as a remark but is no longer used. | **Done** |
| 5 | Lemma 3.1: continuation from the cusp | Formal uniqueness on 0 < \|t\| < 1, plus the identity theorem on the connected affinoid V_λ, which overlaps the cusp disc in an annulus. No comparison theorem is needed. | **Done** |
| 6 | Prop. 5.1: other embeddings | The Galois-equivariance argument is written out: 𝒳_ϕ is defined over ℚ, so g(β) is the specialization at g(s_z). The Fricke symmetry, the kernel of η_s and the CM action at τ_g are all proved. Borel is cited as [BBdJR, Thm. 2.2]. | **Done** |
| 7 | Overconvergence estimates in §2 | Explicit estimate (valuation ≥ j/4 against pole order ≤ j). | Expanded; the constants should be checked. |
| 8 | Normalization ledger | Appendix B. Starred entries were checked against [KLZ] and [BdJ]. | **Done** |
| 9 | Relation to Beukers–Vlasenko | Now stated precisely. [BV-zeta, Thm. 1.4] gives the Frobenius structure and the constants α₁, α₂ (via Γ_p(x)/Γ_p(x/4)⁴) for this operator. It does not treat the p³ truncation term, or any Dirichlet L-values. | **Done** |

### Correction found during the second pass

Lemma 3.2 cited [KLZ, §4.4] for the pairing ⟨v, w⟩ = −Tr(v ∪ w). In fact KLZ's pairing has the opposite sign: ⟨ω̄, ω⟩ = (τ − τ̄)/(2πi). The text now says so, and explains why the final constant is unaffected: b_α is computed from the cup product directly, and the identification of TSym² of homology uses the pairing twice.

## Minor comments

| # | Comment | Change | Status |
| --- | --- | --- | --- |
| 1 | Lemma 5.2 cited lemma numbers in the GSWZ preprint | Replaced by a self-contained derivation from Coleman's limit formula. The preprint citation is removed; [Bes] is kept as "compare", and [Col] is added. The result is consistent with the Gros normalization reg_Gros = (1 − Fr/pⁿ) reg recalled in [BdJ]. | **Done** (add the locator in [Col]). |
| 2 | Lemma 2.1 expansion | The r = 1, 2 computation is shown. The text notes that the sharp bound ν(r) is needed for r = 4, 5, 6. | **Done** |
| 3 | Notation clashes | Taylor transport: T → 𝒯. Row vector v → **c**. Arithmetic Frobenius σ → Fr. Basis vectors u₀, u₂ → **f**₀, **f**₂. h⁽³⁾ → λ₃. Row (B, A, 0) → **b**₀. | **Done** |
| 4 | "W g0(z) = 0" means in F_p | Stated. | **Done** |
| 5 | Supersingular dichotomy | New subsection in the introduction and Remark 6.2. | **Done** |
| 6 | Why Y_j, j ≤ 2, solve D₀Y = 0 | One sentence added. | **Done** |
| 7 | Reproducibility | `verification/` scripts. The data availability statement points here. | **Done** |
| 8 | Reference locators | The locators in [BK], [KLZ], [BBdJR] and [BdJ] were checked against arXiv versions; Borel is now cited via [BBdJR, Thm. 2.2]. Still missing: locators in [Col] (limit formula), [Bes00] (lift independence) and [CCM] (Gysin compatibility). | Mostly done |
| 9 | Affiliation mismatch (manuscript vs. submission system) | AUTHOR-CHECK comment added. | **Open** |
| 10 | Prop. 2.2 "arbitrary lift of R_p" | The reason (the p³ factor) is now stated. | **Done** |

## Remaining items for the author

All of these are marked `% AUTHOR-CHECK` in `paper/main.tex`.

1. That v^{[0,2]} corresponds to w^{[2]} under the duality (§4.2). No sign can arise, but the identification should be stated.
2. Statement numbers in [Bes00] (independence of the Frobenius lift with coefficients), [CCM] (Gysin compatibility) and [Col] (the limit formula).
3. The constants in the overconvergence estimate in §2.
4. Affiliation.
