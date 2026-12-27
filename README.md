# Rank transfer in two orders of contraction

Companion Lean project for [*Intermediate spaces and sharp local bounds for six-party Schmidt ranks*](https://github.com/jacobalansussman/six-party-schmidt-ranks/blob/main/paper/main.tex) by Jacob A. Sussman. The formal result concerns the linear maps underlying two tensor flattenings. The unrestricted exponent-four inequality remains open.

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

## Authorship and licensing

Jacob A. Sussman directed the project. ChatGPT drafted the Lean proofs, code and exposition. No independent peer review is claimed. The software and project files in this verification snapshot are distributed under [Apache-2.0](LICENSE). The separately linked manuscript is outside this grant. See [NOTICE](NOTICE) for attribution.
