# Research record for Erdős problem 661

## Current status

A proposed proof of the full planar bound for two disjoint equal-sized classes is in [bipartite.pdf](bipartite.pdf). It is awaiting independent review. The [$50 problem entry](https://erdosproblemaday.com/problem/661) and [Bloom's formulation](https://www.erdosproblems.com/661) were checked against [the database](https://github.com/teorth/erdosproblems) and [the formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/661.lean).

### Literature check, 20 December 2026 UTC

- [Erdős and Pach (1990)](https://doi.org/10.1007/BF02122780) provides original context. The [earlier tracker report](https://www.erdosproblemaday.com/report/661) investigates a family of arithmetic configurations. Its order of growth matches the proposed bound.
- [Price v1](https://hexagonmath.org/2612.03581v1) treats all distances of a single set. Its detailed estimates and proof are essential inputs. [Goel](https://hexagonmath.org/2612.04101) investigates the structure of sets with few distances. No earlier proof of the full two-class statement was found in the searches. This is not a priority guarantee.
- The additional growth argument uses [Tao, Theorem 6.10](https://arxiv.org/abs/math/0601431) and [He, Theorem 2](https://arxiv.org/abs/1611.09639).

### Obstacles and changes

1. Applying the one-set bound to the union gives no lower bound for the mixed distances alone. Even the sparse set extracted in Price's spatial induction might be monochromatic. The proof now separates the case of two substantial sparse populations from that of just one.
2. A direct spectral argument using a high collision probability gave an upper exponent of 2.42 for the approximate group. Growing just the translations cannot beat this in dimension two. The revised argument keeps actual maps of large overlap through the product steps. The number of maps per angular interval has exponent at most 1.42. Retaining the angular factor on both sides makes planar translation growth sufficient.
3. Comparing outliers only to each other fails for a single-color outlier set. Choosing the largest sufficiently populated dyadic bin bounds the sampled list on most opposite partners as well. Fixing a target endpoint in the unrecorded case then bounds the possible sources.
4. A single star can miss almost an entire color. Two stars with a common edge suffice for heights and boxes. For the sieved difference set the two-edge argument applies within each color. A middle good edge provides many three-term representations of mixed differences.

### Internal review

Three separate AI reviewers with fresh contexts were asked to look for counterexamples and invalid inferences. Their main assignments were geometry and entropy, local arithmetic and the rotation model, and the global argument including the sieve and iteration. Each returned a favorable assessment of the adaptation subject to the external dependencies. The following points were corrected or clarified.

- Two successive majority choices yield at least $n/(4W^5)$ points. The constant loss leaves the required power savings intact.
- In the removal estimate P (15.8) all multiplicities and both endpoints use the same set $P_0$ with the requisite spread in the unrestricted case.
- The aggregate congruence estimate P (26.7) is used alongside P (26.5) in the transfer of agreement moments.

The reviewers did not independently verify every result inherited from Price. The finite tests in [check.py](check.py) and reference map in [references.py](references.py) are reproducible checks. Their scope is described in the README.

### Next step

Seek external scrutiny of the sparse-grid argument in Sections 3–4, the change of domain in the comparison lower bounds, and the underlying estimates of Price v1. Any future revision of that preprint should be compared against the exact cited source before updating the proof.
