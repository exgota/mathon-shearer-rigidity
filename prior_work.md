# What the literature establishes

Literature check, 11 December 2026. This note distinguishes statements we can trace to earlier work from the claims for which we found no equivalent. It makes no priority claim.

## The closest overlap

Younes Mouhib's [switching study, pp. 1–3](https://github.com/ysmouhib/ramsey-bounds-repo/blob/e76a3070d90baffb3769017053173bebb6c41610/docs/graph_switching_ramsey.pdf) is present in the [5 December archive, version 1.0.3](https://doi.org/10.5281/zenodo.24861909). The study reports that the Paley graph on 101 vertices has a unique six-free switching, and the class formed by adjoining an isolated vertex has none. Switching the extra vertex turns it into a universal vertex, so this is the same order-102 class used here. The archived SAT summaries give the two verdicts. We did not rely on them to verify our proofs.

Mouhib also gives the switching mean via coherent subsets, reports the 1,236,240 coherent six-sets and the 2,472,480 monochromatic six-sets in the double, and relates missing points to switching counts at order 17. The companion program tests three restrictions at each size from 12 to 16 and the whole 17-point graph at size 17. Its pattern is an important precedent. We found no all-subsets calculation there for the 91–100 point range of the order-102 matrix.

### What one can already deduce

Take a six-free set containing both copies of a point. The other vertices split according to which copy they meet in red. Neither part can contain a monochromatic five, as either color would extend through one of the copies. [Angeltveit and McKay, Theorem 1.1](https://arxiv.org/pdf/2409.15709#page=1) give R(5,5) ≤ 46. Thus this set has at most 2 + 2 × 45 = 92 vertices.

Consequently a six-free set of size 101 or more uses at most one copy per point. At 101, send the unique omitted point to infinity. Mouhib's uniqueness result leaves just the two global signs, which yield the two red neighborhoods over that point. His order-102 result excludes the larger case. This gives 102 × 2 = 204 largest sets of size 101. We treat that conclusion as a consequence of earlier work. Section 4 gives a separate, reproducible proof.

## Where the present argument goes further

| Claim | Comparison |
| --- | --- |
| Theorems 1 and 2 | For every specified restriction to 91–100 points we force a unique missing row for each legal signing. The proof also handles arbitrary induced subsets of the double, including the two-copy issue at 91 and 92. The endpoint computation alone does not establish that these smaller sets extend. |
| Lemmas 3 and 4 | A 40-point configuration has exactly 62 normalized signings. The 3,906 forbidden extensions force a row on any larger set containing it. A finite cover places a projective image of that configuration in every 91-set. |
| Lemma 5 | The maximum size avoiding a red four and a blue five in the 50-point neighborhood of Paley(101) is 20. A subset of Paley(101) with no monochromatic five therefore has at most 41 vertices, giving the two-copy bound of 84. |
| Corollaries 6 and 7 | Every switching on all 102 points withstands eleven arbitrary edge changes. The number of switchings at each deletion distance through eleven is determined exactly. |
| Proposition 8 | The 22-change obstruction assumes a set of at most eleven vertices meeting every original monochromatic six. It does not apply to all switchings. |

We found no equivalent of the uniform 91–100 classification or these edit bounds in the material examined. The most direct way to challenge that assessment would be to identify an earlier theorem on large induced subgraphs of the Taylor graph or a restriction theorem for the associated regular two-graph.

## Related results and distinctions

- [Shearer (1986)](https://research.ibm.com/publications/lower-bounds-for-small-diagonal-ramsey-numbers) and [Mathon (1987)](https://doi.org/10.1016/0095-8956%2887%2990067-0) are the antecedents of the doubling construction. For the equivalence in the quadratic case see [Xu and Radziszowski, §2](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v16i1n1/pdf/#page=2). [Brouwer, §1](https://aeb.win.tue.nl/preprints/locallypaley.tex.gz) describes the locally Paley Taylor graph and its neighborhoods.
- [Xu, Xie and Radziszowski, construction (15)](https://www.cs.rit.edu/~spr/PUBL/paper45.pdf#page=8) use an induced 101-point copy in the double. [Xu, Xie, Exoo and Radziszowski, pp. 12–14](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v11i1r35/pdf#page=12) discuss doubling and inversion. The existence of that copy and the change of coordinates are classical.
- [Freitas Ramos, Hulak and de Queiroz, §6](https://hexagonmath.org/pdf/2612.00338v2#page=10) specify the same graph up to swapping the two infinity labels. Their [Proposition 7.4](https://hexagonmath.org/pdf/2612.00338v2#page=14) excludes a 94-point induced Paley restriction inside any six-free host of order at least 102. The ambient graph and the quantifiers differ. The conditional remark in §5 applies their result after we identify the restriction. Theorems 1 and 2 and the edit bounds do not use their proposition. The reference is **Hexagon 2612.00338v2**.
- [Lemonidis, Table B.1](https://doi.org/10.5281/zenodo.24690393) records the 36,360 five-cliques of Paley(101) and 1,800 through zero. We recompute these counts. [Exoo and Tatarevic, §3.4.1](https://arxiv.org/pdf/1504.02403) use Paley(101) to seed other Ramsey constructions.
- [Krohn-Grimberghe, §§4–5](https://github.com/Percivio-Ltd/certified-science/blob/main/results/cayley-order104-exclusion/PREPRINT.pdf) treats Cayley and distance colorings. [Yu's mixed-pair argument](https://doi.org/10.5281/zenodo.24804229) requires all four edges between each pair of blocks to have the same color. The Taylor graph has two of each color between different fibers. These restrictions are different.

## Search limits

We searched for both the graph and the obstruction, using the names Mathon–Shearer, Taylor graph, antipodal double cover, locally Paley, Paley two-graph, Seidel switching, signed conference matrix, induced Ramsey subgraph, extension, rigidity and edge recoloring. We checked [Small Ramsey Numbers, revision 18](https://www.cs.rit.edu/~spr/ElJC/ejcram18.pdf), publication indexes, preprint servers, public code and data archives. OpenAlex returned 48 distinct citing records across the two original papers. This is a count of indexed records screened by title, not a count of full texts read.

The two original journal articles were checked through abstracts, publication records, the [Shearer review](https://zbmath.org/0614.05037), the [Mathon review](https://zbmath.org/0606.05047) and later derivations. Full text of those two originals was unavailable in this search. No exhaustive subscription-index review was performed. Unindexed manuscripts, other terminology and general results implying a special case remain possible. The result has not undergone human peer review.
