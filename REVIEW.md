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
