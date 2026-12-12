# Literature comparison · 12 December 2026

The search used arXiv, Zenodo, Crossref and the OpenAlex citing-work list for W2083241416. Search terms included Holroyd–Talbot, pendant paths, rooted product, subdivision corona, hereditary EKR and private support groups. Google Scholar returned a verification screen and is excluded from the evidence. This is a comparison of theorem statements and mechanisms, without a claim of priority or a commercial text-similarity score.

## Scope of overlap

- Feghali–Hurlbert–Kamat [Theorem 1](https://doi.org/10.1016/j.disc.2020.112121) covers disjoint three-vertex paths through half the number of paths. Its wider conjectured range is outside Theorem A.
- The [single-root spider preprint](https://doi.org/10.5281/zenodo.24993414) covers single-root instances. The [ordinary corona preprint](https://doi.org/10.5281/zenodo.25075717) uses a partition into cliques with closed-neighborhood representatives. Its hosts are well-covered. A two-edge attachment to every vertex can have maximal independent sets of different sizes.
- [Carrion et al. v1](https://arxiv.org/abs/2510.22103v1), Sections 1–4, join the entire private clique to the base vertex. Their positive results use a complete base. Their pendant path has a path base and direct leaves, and the negative results concern ranks above half.
- Peng–Wu [25019793](https://doi.org/10.5281/zenodo.25019793), Theorem 3, requires an independent witness set under closed-neighborhood inclusion. [25021477](https://doi.org/10.5281/zenodo.25021477), Theorems 3 and 5, covers triples at minimum facet size six and trees with at most one residual edge, respectively.
- Peng–Wu [25029036](https://doi.org/10.5281/zenodo.25029036), Theorem 4.2, includes the weak boundary for a clique plus isolates on minimal representatives. Theorem 4.3 treats trees with at most one edge after deleting a residual vertex, with additional slice hypotheses at equality. Corollary 5.5 gives a core-tree construction with at least ceil(90q) leaves per support, q at least two. Multiple single-leaf supports do not meet that leaf requirement.
- [25064788](https://doi.org/10.5281/zenodo.25064788) covers rank four at minimum facet size eight. [25068121 v2](https://doi.org/10.5281/zenodo.25068121) gives the general ceiling of 2.745 times the rank, improved to 2.744 for ranks at least 200,000, and a rank-five result from minimum facet size thirteen.
- The weighted input is [Ellis–Filmus–Friedgut v3, Theorem 2](https://arxiv.org/abs/2609.28404v3), equivalently [Chang–Liu–Liu v1, Proposition 5.3](https://arxiv.org/abs/2609.19123v1) for the application. The escape-path star comparison is credited in Section 5.

## Boundary test

The three K6-e profiles in the independent script have minimum facet size 10, rank 5 and at most 33 vertices. Every root and every terminal leaf must stay under closed-neighborhood witness reduction. The roots induce a complete graph minus one edge. Even the pure-row equal-inclusion sampler in 25029036, Proposition 5.1, cannot apply directly. If a random independent set B of size at least 10 contained each independent five-set with probability g > 0, let t be the probability of containing four fixed terminal leaves. The five roots in a clique give 5g ≤ t by mutual exclusion. Counting further points conditional on those leaves gives 6t ≤ (33−4)g, a contradiction. This excludes that sampling hypothesis only.

The checked sources give substantial partial overlap. We found no direct theorem with the complete graph and rank quantifiers of the two results.
