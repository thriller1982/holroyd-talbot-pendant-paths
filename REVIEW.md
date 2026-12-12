# Proof review and finite checks

Internal AI-assisted review, 12 December 2026. No external peer review or formal certification is claimed.

* Sections 1 and 6. A last edge contributes exactly one vertex to every maximal independent set. Independent domination of the roots without short arms may use other roots. The three-vertex path test distinguishes this from domination inside the target.
* Sections 3 and 4. The Fourier coefficients belong to one maximal Boolean extension for all weight layers. The weight of the empty trace is retained. Stability excludes an empty trace among the selected members. The extension count uses surviving owners, including isolated ones. For width two the extra unused owner supplies a second copy of the preceding layer.
* Sections 4 and 5. Conditional comparisons use positive prefixes. A separate coupling for each trace suffices for expectation. The orientations themselves must be shared, or disjoint traces might both survive. The isolated edge calculation uses the exact degree-two first vertex. The final leaf injection has three disjoint image types.
* Section 7. The exhausted hub has probability about 0.50037005874. This invalidates fair domination for this method alone.

## Reproduction

From the repository root in PowerShell, with Python 3.12.14 used for the recorded outputs,

```powershell
Get-ChildItem tools/*.py | ForEach-Object { python -I -B $_.FullName; if ($LASTEXITCODE) { throw $_.Name } }
```

See the matching text logs in `evidence/`. The two-edge controls tested 1,143,522 conditional comparisons. The visible-core controls tested 273,372. Their 649 profiles include cases skipped before detailed testing and use an upper bound on the minimum facet size. The mixed test independently checked 507 hosts and a strict-gap example.

The independent program builds the actual graphs, enumerates maximal independent sets via complement cliques and searches the intersection graph for a clique larger than the largest star at ranks up to three. At ranks four and five it checks counts, weights, conditional probabilities and injections only. Its 11 examples include cyclic bases and cases beyond the density threshold. The two computations in Section 7 use polynomial multiplication and a binomial sum respectively. Finite tests cannot establish the universal claims.
