# Hardin's five-column arrays: the empirical recurrence and Barker's generating function

**Authors:** Haobo Ma, Wenlin Zhang

We prove both empirical formulas in the FORMULA section of OEIS A203980, revision 9: the fourth-order recurrence for Hardin's five-column arrays and Colin Barker's generating function. The diagonal constraints preserve checkerboard parity. A two-state transfer for the two-cell halves of the rows explains the denominator and its minimal order four. We also settle the remaining empirical formulas and recurrence orders listed in Hardin's companion table.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24636932](https://doi.org/10.5281/zenodo.24636932)
- Concept DOI: [https://doi.org/10.5281/zenodo.24636931](https://doi.org/10.5281/zenodo.24636931)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [hardin203980](https://mathesis-omega-research.apps.chrono-ai.fun/papers/hardin203980?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Hardin's five-column arrays: the empirical recurrence and Barker's generating function. Mathesis, version 2. https://doi.org/10.5281/zenodo.24636932

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/b49553d10fa7d124749c36dfcd24c77dbe305e47/D5/S3/StatisticalMechanics/Potts/DiagonalStripDefects/HardinA203980Strip.lean) | No public receipt |
| Theorem (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/b49553d10fa7d124749c36dfcd24c77dbe305e47/D5/S3/StatisticalMechanics/Potts/DiagonalStripDefects/HardinA203980Strip.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
