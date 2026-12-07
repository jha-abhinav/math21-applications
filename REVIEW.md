# Review of The World in Rows and Columns

Designed by [Abhinav Jha](https://abhinav_jha.codeberg.page/). Status of the first version (December 2026), built from the Math 23B playbook.

## Content
- 27 problems (9 weeks × 3 core problems), 81 checked parts (79 numerical, 2 multiple choice), two hints per part, a whiteboard checklist, a full solution, and a discussion answer per problem.
- 38 cited sources (see `DATA_SOURCES.md`), every one opened and read on 2026-12-07; secondary sources (encyclopedias, news reports, Wikipedia for coordinates and match results) are labeled as such in their notes.
- 27 model figures drawn from the model equations, and a home-page map of the 18 problems with a location.
- Weekly topics follow the UCSC catalog description of Math 21 and recent public course pages and syllabi; readings link to David Austin's *Understanding Linear Algebra* (CC BY 4.0). `SKILL_COVERAGE.md` shows where each skill is practiced.

## Verification
- `source/validate_math.py`: every checked answer re-derived independently in SymPy from the model (row reduction, null spaces, determinants, characteristic polynomials, normal equations), plus sanity checks against published values: ICAO's 3.157 kg of CO₂ per kg of fuel, the D65 and D50 white points, the published gypsum cell volume and density, the published loggerhead stable stage distribution, Hamming's 16 codewords, NOAA's net 2 O₃ → 3 O₂, and the Uranus period. `prose_checks` re-derives the numbers quoted in solutions, hints, and discussions.
- `tests/checker.test.cjs`: every expected answer accepted, a wrong answer rejected, rounded answers accepted at each part's precision, coarser answers rejected, LaTeX and Unicode input.
- `source/build_pdfs.py`: all 18 PDFs compile with no errors, overfull boxes, or missing glyphs.
- `tests/validate_site.py`: pages, links, anchors, assets, PDFs, CSVs, MathJax and MathLive bundles, context length, model panels, figures, a storage key distinct from the sibling sites, and GitHub project-subpath compatibility.
- `tests/browser_math_check.py`: every page rendered in headless Chrome at phone width with every hint revealed: no MathJax errors and no sideways scrolling.
- Every figure was looked at and relabeled where text overlapped.
- Before the first commit, every number in the prose was recomputed. Fixes made then: the air needed per kilogram of fuel (oxygen is 23% of air by mass, not a fifth); the Lake Huron powers $(98/99)^{20}$ and $(21/22)^{20}$; the ion deviations of the rounded ORS recipe (up to 1.4%, not 1%); the density gap for gypsum; the sum of the omitted tidal constituents; and an unsourced claim about the silver content of the medals, now removed.

## Revision log: three exposition passes (December 7, 2026)
1. **Problem prose.** Every context, prompt, hint, solution, and discussion was re-read against the computed values.
   - Paris medals discussion: the reflection asked which combination "comes closest" to pure silver, which has no precise meaning without a projection. It now asks which combinations contain no iron ($x+y+z=0$, that is $x(\mathbf g-\mathbf s)+z(\mathbf b-\mathbf s)$) and shows that none of them is pure silver, which is a second proof that $(0,1,0,0)$ is not in the span.
   - Unsourced or speculative statements were replaced by ones the sources support: uplift of the Santa Cruz Mountains (now just the relative motion of the two blocks at depth), the Fermi resonance in CO₂, the reason for the gap between the loggerhead model's 4.84% and the paper's 4.96%, and what the sunflower study says about its non-Fibonacci 18%.
   - The jet fuel reality check now says what ICAO's constant implies about the fuel's carbon content, not what real fuel "must" be. The Hong Kong reality check quantifies the half-year harmonic: it shortens the residual from 2.24 °C to 0.53 °C.
   - Smaller fixes: a garbled PageRank hint, the Loma Prieta context sentence on the span, and curly quotation marks throughout (opening quotes were checked separately).
2. **Week level.** Each overview ("The idea this week", 145–175 words) was checked to name the central idea and how each of the three problems uses it; Week 5's now ties matrix products to the color pipeline of its second problem. "Key facts" now state their hypotheses: diagonalization needs $n$ independent eigenvectors; the Markov convergence fact applies to starting vectors whose entries add to 1; the power method needs a strictly dominant eigenvalue and a nonzero component along its eigenvector; symmetric matrices have perpendicular eigenvectors for different eigenvalues. New facts cover what the problems use: parametric form and the dimension of a solution set (Week 2), projections and onto maps (Week 4), $\det(AB)$ and $\det A^T$ (Week 6), and row reduction modulo 2 for Hamming's code (Week 7).
