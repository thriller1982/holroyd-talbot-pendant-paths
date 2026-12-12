# The Holroyd–Talbot Conjecture for Graphs with Pendant Paths of Length Two and Three

**thriller1982** · [ORCID](https://orcid.org/0009-0005-9968-512X) · Preprint v1.0.0 · 12 December 2026

[Zenodo DOI 10.5281/zenodo.25110664](https://doi.org/10.5281/zenodo.25110664) · [English PDF](manuscript/pendant-paths-en.pdf) · [中文论文](manuscript/pendant-paths-zh.pdf) · [Release](https://github.com/thriller1982/holroyd-talbot-pendant-paths/releases/tag/v1.0.0)

Let G be any nonempty finite simple graph. Attach one or more private paths to each vertex, with all lengths measured in edges. For p paths of length two, the smallest maximal independent set has size p, and at every rank r with 1 ≤ 2r ≤ p a largest intersecting family of independent r-sets is a star at an attached leaf. For paths of lengths two and three together, we determine the minimum size of a maximal independent set by partial independent domination in G. We obtain the same star conclusion at legal ranks satisfying φr ≤ ηp, where φ is the golden ratio and η is 5/6, improved to 1 if each vertex has at most one two-edge path. In particular, for purely three-edge attachments the full legal range follows when p ≥ (2+√5)μ(G). The proof combines biased complementary choices with a weighted Boolean star inequality.

Here legal means 1 ≤ r ≤ floor(μ/2), including equality. The paper concerns existence of an optimal leaf star. It leaves unrestricted sparse three-edge attachments and equality classification open.

## Reproduction

The two XeLaTeX sources are in `manuscript/`. Run XeLaTeX twice on each source. The Chinese edition uses xeCJK with SimSun and SimHei. Both editions contain the same results. AI assistance is disclosed in the paper.

Run each Python script in `tools/` with Python 3.12 and assertions enabled. [Verification notes](REVIEW.md) describe scope and limitations. The [literature audit](LITERATURE-AUDIT.md) distinguishes overlapping results from general coverage. The archive manifest covers all tracked files except itself.

Paper and documentation © 2026 thriller1982, [CC BY 4.0](LICENSE-DOCS.md). Code under [MIT](LICENSE).
