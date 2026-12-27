# Six-party Schmidt ranks

**Intermediate spaces and sharp local bounds for six-party Schmidt ranks**  
Jacob A. Sussman · December 2026

[Read the paper](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Prior work and novelty](paper/Novelty.md) · [Submission record](submissions/README.md)

For a six-party tensor, let $r_I$ be its flattening rank at the cut separating $I$ from its complement. We investigate the proposed inequality

$$
r_{ABC}^4\le r_{AD}r_{BC}r_{EF}r_{ABE}r_{ABF}r_{ACE}r_{ACF}.
$$

**The general inequality remains open.** Theorem 9 constructs invertible tensors of equal local dimension $n=q^4$ for which the ratio of the two sides tends to one, while all four local comparison ratios grow as $(1+o(1))n$. The manuscript also describes the structure forced by minimal intermediate dimensions.

| Material | Contents |
|---|---|
| [Hexagon](submissions/Schmidt-Hexagon.zip) | Self-contained pdfLaTeX manuscript |
| [Palomar](https://github.com/jacobalansussman/six-party-schmidt-ranks/tree/cabcf0c91f98f0634d7e32a13f6879fdacc7da9e) | Licensed project at the fixed verification commit [`cabcf0c91f`](https://github.com/jacobalansussman/six-party-schmidt-ranks/actions/runs/52150316660) |
| [Prove2Me](submissions/Schmidt-Prove2Me.zip) | Definition, eight theorem statements and solutions, dependency order, metadata and extracted types |
| [Exact computations](checks/check.py) | Finite-field calculations and [expected output](checks/checks.txt) |

## What Lean verifies

Take linear maps over a field with finite-dimensional intermediate space $V$. The map $Z$ out of $V$ acts independently on each coordinate of a finite family. For $A$ into $V^I$ and $B$ into $V^J$, write $r$ for rank and $Z^{[I]}$ for the coordinatewise map. Then

$$
|I|\big(r(B)-r(Z^{[J]}B)\big)
\le |J|\big(|I|\dim V-r(Z^{[I]}A)\big).
$$

The same kernel limits both compositions. The loss on the left before multiplying by $|I|$ is at most $|J|\dim\ker Z$. The defect on the right before multiplying by $|J|$ is at least $|I|\dim\ker Z$. The first input need not be onto. No invertibility, Hilbert space structure, genericity or common choice of basis is assumed.

For the paper take $V=L\otimes F$ and $|I|=b$, $|J|=e$. The second map into the intermediate space consists of $f$ copies of the reshaped first tensor factor, followed by a coordinate permutation. Thus $b(fu-p)\le e(b\ell f-R)$. At full intermediate rank the alternate rank is exactly $fu$ when $b>0$.

## What is compared

All names are in `SchmidtRoutes`. The definition `copies` is identical on both sides. All eight theorem statements are in `Challenge.lean`, with the required statement-only placeholders. All proofs are in `Solution.lean`. Only the latter is the proof development.

| Name | Meaning |
|---|---|
| `loss` | Rank lost in a composition |
| `kernelCopies` | Nullity of a family of copies |
| `twoOrders` | Rank loss in two orders of composition |
| `saturation` | Full intermediate rank prevents loss in a second composition |
| `reshapedRank` | Rank of independently repeated maps after reshaping |
| `routeBound` | Quantitative rank transfer after reshaping |
| `oneMinimum` | Exact alternate rank at full intermediate rank |
| `sharpBound` | Disjoint products at the full-pair threshold |

The numerical lemma assumes $n^6\le abcd$. It cannot establish that hypothesis for an arbitrary tensor. Neither the identification of the abstract operators with all the tensor flattenings nor the construction and normal forms are formalized. No unconditional exponent-four result is claimed. These are elementary consequences of rank–nullity and order, and we claim no priority for their underlying linear algebra.

## Reproduction

The project root contains the complete formalization, its statement mirror and the Palomar metadata. Run `bash verify.sh` on Linux with Elan, Python 3 and bubblewrap. This builds both modules on Lean 4.37.1, prints the proof dependencies, runs leanchecker, and compares the two modules with the default Lean kernel, NanoDa and con-ron. Only `Challenge.lean` contains intentional statement placeholders. Mathlib is pinned to `58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf`.

Run `python3 checks/check.py` and compare the result with [checks/checks.txt](checks/checks.txt). The test uses only the Python standard library and exact arithmetic over a finite field or the rationals.


To reproduce the Prove2Me files, use `bash stage-prove2me.sh /tmp/schmidt-fresh` with an unused destination, then `python3 archive_check.py /tmp/schmidt-fresh/Schmidt-Prove2Me.zip`. This runs against Lean 4.33.1 and the separate Mathlib pin described in [Prove2Me.md](Prove2Me.md). The script makes no publication requests.

To rebuild the paper, run `pdflatex -no-shell-escape -halt-on-error main.tex` three times in the paper directory. The [checksums](submissions/SHA256SUMS) cover the distributed files. [Continuous verification](https://github.com/jacobalansussman/six-party-schmidt-ranks/actions/workflows/schmidt.yml) checks the Lean project, exact computations, typeset article and both submission bundles.

## Authorship and rights

Jacob A. Sussman directed the research. OpenAI's ChatGPT assisted with the proofs, implementation, literature review and manuscript. No independent peer review or venue acceptance is claimed.

[Apache-2.0](LICENSE) applies to the software and formalization. See [NOTICE](NOTICE) for attribution. The paper, its source and accompanying research notes are separate works outside this software license.
