# Submission record

**Intermediate spaces and sharp local bounds for six-party Schmidt ranks**  
Jacob A. Sussman · 27 December 2026

## Hexagon

Upload [Schmidt-Hexagon.zip](Schmidt-Hexagon.zip) or its only file, [main.tex](../paper/main.tex). Use [main.pdf](../paper/main.pdf) to review the typeset article. No auxiliary files or shell escape are needed. The formalization and computation links are embedded on page 8. Confirm the contributor identity and ORCID and select the paper's distribution terms on [Hexagon](https://hexagonmath.org/about). The software license is separate.

Suggested subject areas are quantum information and multilinear algebra. The manuscript uses MSC 2020 codes 15A69, 15A03 and 81P45.

### Abstract

We study a proposed inequality for seven flattening ranks of a
six-party tensor. In a balanced invertible format, one minimal
transversal rank suffices for the inequality. We describe the structure
forced by two, three and four minima. We also construct invertible tensors
of local dimension $n=q^4$ for which the ratio in the proposed
inequality tends to one, while all four local comparison ratios
grow as $(1+o(1))n$. This constant is optimal for the minimum of
the four ratios among tensors of the same format satisfying the
inequality with the distinguished pair of full rank.
Four low-rank perturbations suffice to impose eight maximal pair
ranks on an invertible counterexample, should one exist. The
unrestricted exponent-four inequality remains open.

### AI disclosure

ChatGPT assisted with proof development, computational experiments, literature screening, writing, revision and the Lean implementation under Jacob A. Sussman's direction. The formalization covers the intermediate linear maps and a numerical estimate. The tensor construction and classification are written proofs. No independent peer review is claimed.

## Palomar

Use the [software-only snapshot](https://github.com/jacobalansussman/six-party-schmidt-ranks/tree/cabcf0c91f98f0634d7e32a13f6879fdacc7da9e) with the [submission form](https://submit.palomar-registry.org/) and [submission guide](https://palomar-registry.org/how-to-submit). This exact commit contains the formal project and the Apache-2.0 license. The article, its TeX source and publication archives are outside this snapshot.

| Field | Value |
|---|---|
| Repository | `jacobalansussman/six-party-schmidt-ranks` |
| Commit | `cabcf0c91f98f0634d7e32a13f6879fdacc7da9e` |
| Optional project, comparator and metadata paths | Leave blank for the root layout |
| Title | Rank transfer in two orders of contraction |
| Origin | Source-based formalization |
| Software license | Apache-2.0 |
| Toolchain | Lean 4.37.1 |
| Mathlib | `58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf` |

[Challenge](https://github.com/jacobalansussman/six-party-schmidt-ranks/blob/cabcf0c91f98f0634d7e32a13f6879fdacc7da9e/Challenge.lean) · [Solution](https://github.com/jacobalansussman/six-party-schmidt-ranks/blob/cabcf0c91f98f0634d7e32a13f6879fdacc7da9e/Solution.lean) · [Metadata](https://github.com/jacobalansussman/six-party-schmidt-ranks/blob/cabcf0c91f98f0634d7e32a13f6879fdacc7da9e/formalization.yaml) · [Verification run](https://github.com/jacobalansussman/six-party-schmidt-ranks/actions/runs/52150316660)

The submission concerns eight declarations. The paper's material about tensor flattenings is the motivation for these results. No proof of the full paper or the unrestricted inequality is included. Sign in as a responsible maintainer during submission and retain the private status link.

## Prove2Me

Use [Schmidt-Prove2Me.zip](Schmidt-Prove2Me.zip) with the [full-project guide](https://prove2.me/references/upload_full_project.md). This is an upload workspace with API payloads, source links and proof files. See [the deposit sequence](../Prove2Me.md). No account credentials are included.

**Proposed mission**  Rank transfer between two tensor contraction orders

A shared linear map acts on two different families of coordinates. Bound the dimensions lost in one order using the rank defect in the other. Show that full rank in the first order fixes the alternate rank exactly after a reshaping.

1. Compute the rank loss for a composition and the kernel dimension of repeated maps.
2. Prove the two-order comparison and its saturation case.
3. Compute the reshaped rank and deduce `routeBound` and `oneMinimum`.

The arithmetic lemma `sharpBound` is independent. If the mission is restricted to rank transfer, omit this optional node and its solution. Check live environments, identifier availability and the account before registering any records. Platform verification follows registration.

## Scope of this release

This repository prepares submissions. Hosting these materials on GitHub does not register them on the three services or confer a publication license for the paper.
