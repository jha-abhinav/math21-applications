"""What belongs to this course alone. The other generators, scripts, styles, and tests are the same files in the
Math 21 and Math 22 repositories: change them in one, copy them to the other."""

NUMBER = 21
TITLE = "The World in Rows and Columns"
REPO = "math21-applications"                  # the name in the site's address
STORE = "math21-rows-columns-v1"              # where a browser keeps the answers; must differ from the sibling sites
SUBJECT = "linear algebra"
ULA = "https://understandinglinearalgebra.org/"  # the free textbook that the weeks link to
SYMBOL = "λ"
READINGS = f'<a href="{ULA}"><cite>Understanding Linear Algebra</cite></a> by David Austin (free, CC BY 4.0).'
TEXTBOOKS = [
    (ULA, "Understanding Linear Algebra", "David Austin, Grand Valley State University (CC BY 4.0)",
     "The free readings linked from every worksheet; its habit of asking what a computation means before doing it."),
]

HERO = {
    "eyebrow": "Math 21 · Linear algebra · Real data",
    "title": "Put the world<br>in rows and columns.",
    "text": "Nine weeks of real questions, from a rice field in Tamil Nadu to the Antarctic ozone hole and from Paris 2024 medals to the Polynesian Triangle. "
            "Use published data to practice row reduction, matrix transformations, determinants, eigenvalues, and least squares.",
    "map": "World map with a dot for each place the problems visit, from the Polynesian Triangle to Jaipur, and from the Atacama Desert to Paris",
}
ENTRY_TIPS = ["In a matrix, write 0 for a missing term. A row that stands for an equation may be multiplied by any nonzero number."]
MAP_BOTTOM = 13  # how much of the southern edge the home-page map leaves out
CONVERSIONS = ("1 Å = 10⁻¹⁰ m, so 1 Å³ = 10⁻²⁴ cm³ · 1 mmol = 10⁻³ mol · Avogadro constant 6.02214076 × 10²³ mol⁻¹ · 1 km³ = 10¹² L · 1 ha = 10,000 m²")

COURSE_NOTE = ("The weekly topics follow the UCSC catalog description of Math 21, Linear Algebra (systems of linear equations, matrices, determinants, abstract vector spaces, "
               "linear transformations, inner products, the geometry of Euclidean space, and eigenvalues), and the order of recent public Math 21 course pages and syllabi.")
TITLE_NOTE = ("The collection travels the world like its sibling, <i>Around the World in 80 Integrals</i>, but in a matrix’s rows and columns. "
              "The weekly subtitles borrow from Fyodor Dostoevsky (<i>Crime and Punishment</i>), Jane Austen (<i>Pride and Prejudice</i>), Oscar Wilde (<i>The Picture of Dorian Gray</i>), "
              "Thomas Hardy (<i>The Return of the Native</i>), Gabriel García Márquez (<i>One Hundred Years of Solitude</i>), Stendhal (<i>The Red and the Black</i>), "
              "Edith Wharton (<i>The Age of Innocence</i>), Graham Greene (<i>The Power and the Glory</i>), and Marcel Proust (<i>Remembrance of Things Past</i>).")

# Where each of a week's four skills is practiced (p = problem)
SKILL_MAP = {
 2: ["p1 steps 1 and 6, p2 step 1, p3 steps 1 and 6", "p1 steps 2 and 3, p2 step 2, p3 step 2", "p1 steps 4 and 6 (no solution), p2 step 3, p3 step 3", "p1 step 5, p2 step 3, p3 steps 3 and 4"],
 3: ["p1 steps 1 and 2; p2 steps 1 and 2; p3 step 3", "p1 steps 3 and 4; p2 step 6; p3 step 4", "p1 step 5; p2 steps 4 and 5", "p3 steps 1 to 5"],
 4: ["p1 steps 1 and 2; p3 step 2", "p2 steps 1 to 3; p3 steps 2 to 4", "p2 step 4", "p1 steps 4 and 5; p3 step 5"],
 5: ["p1 steps 1 and 2; p2 steps 1 and 2", "p1 step 3; p2 steps 3 and 4", "p3 steps 2 and 3", "p1 step 4; p3 steps 3 to 5"],
 6: ["p1 step 2; p2 steps 2 and 5; p3 step 2", "p1 steps 2 and 3; p3 steps 2 to 4", "p1 step 4; p3 step 2", "p2 steps 3 to 5"],
 7: ["p1 steps 1 and 2; p3 step 2", "p1 step 2; p2 step 2; p3 step 4", "p2 steps 1 to 3", "p1 steps 3 to 5; p3 steps 2 to 4"],
 8: ["p1 step 2; p2 step 2; p3 steps 1 and 2", "p1 steps 2 and 3; p3 step 3", "p1 step 4; p2 steps 3 to 5; p3 step 4", "p2 step 4; p3 steps 3 and 5"],
 9: ["p1 step 3; p2 steps 2 and 3", "p2 step 3; p3 steps 2 and 3", "p1 steps 1 to 3", "p1 step 4; p2 step 4; p3 steps 4 and 5"],
 10: ["p2 steps 1 and 2", "p1 steps 2 to 4; p3 steps 3 and 4", "p1 step 5; p2 step 4; p3 step 5", "p3 steps 2 and 5"],
}
