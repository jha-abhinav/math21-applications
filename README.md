# The World in Rows and Columns — Math 21 application worksheets website

Designed by [Abhinav Jha](https://abhinav_jha.codeberg.page/). Available under the [MIT License](LICENSE); bundled MathJax and MathLive keep their own licenses (listed in `LICENSE`). A companion to [Around the World in 80 Integrals](https://jha-abhinav.github.io/math23b-applications/) (Math 23B), built with the same design and code by following its [`PLAYBOOK_FOR_A_NEW_COURSE.md`](PLAYBOOK_FOR_A_NEW_COURSE.md).

A self-contained practice website for UCSC Math 21, *Linear Algebra*, Weeks 2–10: 27 problems, 100 answer checks, hints for every check, complete solutions, one model figure and one place photograph per problem, and worksheet and solution PDFs for every week. All pages, the bundled MathJax and MathLive, figures, photographs, CSV data, and PDFs are local files; there are no external fonts, scripts, API calls, accounts, or analytics.

| Week | Topic | Problems |
|---|---|---|
| 2 | Linear systems, row reduction, free variables | Fertilizer blend for rice (Tamil Nadu) · Balancing jet fuel combustion (ICAO) · Nile flows from the Sudd to Dongola |
| 3 | Linear combinations, span, independence | Paris 2024 medals · Hydrogen from natural gas · Loma Prieta slip in the fault plane |
| 4 | Linear transformations and their matrices | sRGB to XYZ and luminance · ALMA's local frame (Chile) · Jaipur's Samrat Yantra shadow |
| 5 | Matrix algebra and inverses | Oral rehydration salts · Bradford color adaptation · Why CT needs more than rows and columns (London) |
| 6 | Determinants, volume, Cramer's rule | Naica gypsum unit cell (Mexico) · Pulse oximetry · The Polynesian Triangle |
| 7 | Subspaces, bases, rank, coordinates | Hamming's code (Bell Labs) · Monterey tides · The Antarctic ozone cycle |
| 8 | Eigenvalues and eigenvectors | Vibrations of CO₂ · Loggerhead turtles · Iceland spar |
| 9 | Diagonalization, dynamical systems, Markov chains | PageRank · Manchester's sunflowers · Pollution in Lakes Michigan and Huron |
| 10 | Orthogonality and least squares | Kepler's third law · Hong Kong's seasonal cycle · Ratings for 2022 World Cup Group C (Qatar) |

## Host on GitHub Pages

Follow [the GitHub Pages setup guide](GITHUB_PAGES.md). The included workflow validates the site and publishes only `dist/`.

## Open it locally

Open [the website](dist/index.html) in a browser, or serve it so progress is shared between pages:

```sh
python3 serve.py --open
```

## Two problem formats during the transition

Week 2 is written in **steps**; Weeks 3–10 still use the first format (a paper checklist, then parts a, b, c).

A problem in steps is one line of reasoning. Each step gives one idea, first as the field sees it and then as linear algebra, followed at once by boxes that check the work and by the same step worked out. [`source/WRITING_GUIDE.md`](source/WRITING_GUIDE.md) gives the rules for the prose. Nothing is asked for on paper that the page cannot check, so there is no separate checklist or notes box. Published values are stated once, at the top of the problem, and each question says where its data is: the published values or an earlier step. The model figure is offered for comparison only after the step that derives it. Write such a problem with `step(...)`, `matrix(...)`, `fields(...)`, and `choice(...)` from `source/content/common.py`; `source/content/week_02.py` is the worked example. `tests/validate_site.py` enforces the format.

- `matrix(..., compare="rows")` accepts any nonzero multiple of a row, for steps that turn equations into a matrix. Leave `compare` out when the entries themselves matter, as after a row operation.
- `field(..., variable="c", at=[0, 50, 100])` asks for a formula in `c` and compares it at those values.

## Student tools

The answer checker, hints, solutions, and local progress work exactly as in the Math 23B site. Progress is stored under its own key (`math21-rows-columns-v1`), so sibling sites do not overwrite each other on the same `github.io` origin. A few answers are checked to a stated precision (one or three decimal places, the nearest whole number, or the nearest hundred); each such box says so. Multiple-choice parts are graded by the option chosen.

## Source and rebuild

Everything is generated from the week modules in `source/content/` (one Python file per week plus `sources.py`):

```sh
python3 source/build_all.py   # math check, figures, map, pages, PDFs, and every validator
```

or step by step:

```sh
python3 source/validate_math.py     # every checked answer re-derived independently in SymPy, plus numbers quoted in the prose
python3 source/make_figures.py      # one model figure per problem (Matplotlib)
python3 tests/check_figures.py      # render every figure in memory; check label size and overlaps
python3 source/make_map.py          # home-page map (needs pyshp and the Natural Earth file bundled with geopandas 0.14)
python3 source/build.py             # workbook.json, dist/ pages, CSVs, DATA_SOURCES.md, SKILL_COVERAGE.md
python3 source/build_pdfs.py        # 18 PDFs with XeLaTeX (add week numbers to build only those)
python3 tests/validate_site.py && node tests/checker.test.cjs && python3 tests/browser_math_check.py
```

Requirements for rebuilding: Python 3 with SymPy, NumPy, Matplotlib, and pyshp; XeLaTeX with fontspec, tcolorbox, enumitem, booktabs, xurl; DejaVu fonts; Node.js; Chrome or Chromium for the browser check. The finished site needs none of these.

## Model figures

Each problem has one model figure drawn from its equations by `source/make_figures.py`: 27 vector SVGs for the site in `dist/assets/figures/` and matching 220 dpi PNGs for the PDFs in `source/figures_png/`. The script fixes the palette and typography at the top (12 pt body, 12.5 pt axis labels, 13 pt titles, 11.5 pt ticks and legends) and keeps every figure at most 7.5 in wide in its tight bounding box so its type stays large inside the 720 × 500 px `.model-figure` box; `save()` raises any remaining label below 11 pt, exports with consistent padding, and omits timestamps so rebuilds are reproducible. `tests/check_figures.py` renders every figure in memory with Matplotlib's Agg backend and fails if any visible label is below the floor, would render smaller than 13.5 CSS px, collides with another text box, or if an annotation or legend covers plotted data; the tight figure may be at most 7.6 × 5.0 in. To change a figure, edit its function, rerun `python3 source/make_figures.py`, rebuild the PDFs with `python3 source/build_pdfs.py`, and run the checks (or run `python3 source/build_all.py`).

## Photographs and credits

Each problem card carries one photograph of its place or subject above the problem text, with a caption giving the photographer or agency, the license, and a link to the Wikimedia Commons file page. All photographs are public domain or under CC0, CC BY, or CC BY-SA; they keep their own licenses and are not covered by the MIT License of this site. The 27 images live in `dist/assets/photos/<problem-id>.jpg` (resized to at most 1000 px on the long side), and each problem's `photo` entry in `source/content/week_*.py` holds the file name, alt text, credit, license, license URL, and Commons page. The same credits are listed on the [Data & sources](dist/sources.html) page under “Image credits”. To replace a photograph, update that `photo` entry, drop the new JPEG into `dist/assets/photos/` under the same file name, and run `python3 source/build.py` and the validators.

## Not included (compared with the Math 23B site)

YouTube video cards, picture hints, and whiteboard-kit images were not made for this version. The code paths for videos are still in `app.js`, and the playbook explains how to add them.
