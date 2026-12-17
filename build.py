"""Generate the static pages for rafid25git.github.io from one shared masthead.

Edit the CONTENT strings below and re-run:  python3 build.py site
"""
import pathlib, sys

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "site")

NAME = "Rafid Bin Azad"
SITE_URL = "https://rafid25git.github.io"   # public address, used for the copyable entry links
EMAIL = "rafidbinazadon@gmail.com"
PHOTO = "assets/pfp.jpg"        # set HAS_PHOTO = True after uploading a photo here
HAS_PHOTO = False

PAGES = [
    ("index.html", "About"),
    ("left-to-the-reader.html", "Left to the Reader (Math)"),
    ("left-to-the-reader-physics.html", "Left to the Reader (Physics)"),
    ("old-problems.html", "Old Problems"),
    ("old-notes.html", "Old Notes"),
    ("youtube-videos.html", "YouTube Videos"),
]
# The Research page is removed for now. To restore it, add ("research.html", "Research") above
# and the line page("research.html", "Research", RESEARCH) near the end of this file.

# Footer icons. The envelope is drawn here. The YouTube and Facebook icons are the Simple Icons
# (CC0) glyphs, loaded from jsDelivr by the .brand-youtube and .brand-facebook rules in style.css.
ICONS = {
    "email": '<svg viewBox="0 0 24 24"><path d="M2 5h20v14H2V5zm2 2v.5l8 5 8-5V7H4zm16 2.8-8 5-8-5V17h16V9.8z"/></svg>',
    "youtube": '<span class="brand brand-youtube" aria-hidden="true"></span>',
    "facebook": '<span class="brand brand-facebook" aria-hidden="true"></span>',
}

FACEBOOK_URL = "https://www.facebook.com/rafid.binazad/"
SOCIAL = [("youtube", "https://www.youtube.com/@rafidbinazad5321", "YouTube"),   # footer icons, after Email
          ("facebook", FACEBOOK_URL, "Facebook")]
if EMAIL:
    SOCIAL.insert(0, ("email", f"mailto:{EMAIL}", "Email"))

KATEX = """  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"
    onload="renderMathInElement(document.body,{delimiters:[{left:'$$',right:'$$',display:true},{left:'\\\\(',right:'\\\\)',display:false}]});"></script>"""


def masthead(active):
    initials = NAME.split()[0][0] + NAME.split()[-1][0]
    mono = (f'<img class="monogram" src="{PHOTO}" alt="{NAME}">' if HAS_PHOTO
            else f'<div class="monogram" aria-hidden="true">{initials}</div>')
    nav = "\n".join(
        f'      <li><a href="{"./" if f == "index.html" else f}"'
        f'{" class=\"active\"" if f == active else ""}>{label}</a></li>'
        for f, label in PAGES)
    return f"""  <header class="masthead wrap">
    <div class="id">
      {mono}
      <div>
        <h1 class="name"><a href="./">{NAME}</a></h1>
      </div>
    </div>
  </header>
  <nav class="wrap" aria-label="Main">
    <ul class="nav">
{nav}
    </ul>
  </nav>"""


VIEWER_JS = """  <script src="assets/reader.js" defer></script>"""


def page(fname, title, body, math=False):
    full_title = NAME if fname == "index.html" else f"{title} | {NAME}"
    soc = "\n".join(
        f'        <li><a href="{u}" title="{t}" aria-label="{t}"'
        f'{"" if u.startswith("mailto") else " target=\"_blank\" rel=\"noopener\""}>{ICONS[k]}</a></li>'
        for k, u, t in SOCIAL)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{full_title}</title>
  <meta name="description" content="Personal website of {NAME}.">
  <meta property="og:title" content="{full_title}">
  <meta name="theme-color" content="#ffffff">
  <link rel="stylesheet" href="style.css">
{KATEX if math else ""}
</head>
<body>
{masthead(fname)}
  <main class="wrap">
{body}
  </main>
  <footer class="wrap">
    <span>&copy; 2026 {NAME} &middot; Dhaka</span>
    <ul class="social">
{soc}
    </ul>
  </footer>
{VIEWER_JS if 'data-pdf=' in body else ""}
</body>
</html>
"""
    (OUT / fname).write_text(html, encoding="utf-8")


YOUTUBE_URL = "https://www.youtube.com/@rafidbinazad5321"

ABOUT = f"""    <h1>About Me</h1>

    <p>I am {NAME}, from Dhaka, Bangladesh. I hold an MSc in Theoretical Physics from the University of
    Dhaka (2026) and a BSc in Electrical and Electronic Engineering from Bangladesh University of
    Engineering and Technology, BUET (2024).</p>

    <p>In <a href="left-to-the-reader.html">Left to the Reader (Math)</a>, I collect a few of the many
    proofs I have worked out: proofs that the books I have studied leave unfinished, only sketch, or set as
    exercises, together with corrections of mistakes I found in those books. In
    <a href="left-to-the-reader-physics.html">Left to the Reader (Physics)</a>, I connect the physics in
    books with mathematical rigour and explain the physics in depth. Every entry has a short overview, my
    typeset notes, and the book pages with my annotations. <a href="old-notes.html">Old Notes</a>
    currently holds my handwritten notes on number theory and combinatorics, written for mathematical
    olympiads in school and college.</p>

    <p>I also explain topics in mathematics, physics and engineering on YouTube; the videos, and the notes
    I made for them, are on the <a href="youtube-videos.html">YouTube Videos</a> page.</p>

    <p class="contact-lines">Email: <a href="mailto:{EMAIL}">{EMAIL}</a><br>
    YouTube: <a href="{YOUTUBE_URL}" target="_blank" rel="noopener">youtube.com/@rafidbinazad5321</a></p>"""

RESEARCH = """    <h1>Research</h1>
    <p class="lede">Solution spaces of geometric field equations, and the symmetries that obstruct them.</p>

    <h2>MSc Thesis &middot; 2026</h2>
    <div class="entry">
      <div class="when">Univ. of Dhaka</div>
      <div>
        <div class="title">Linearization Stability of the Bach Equation in Conformal Gravity</div>
        <div class="meta">Supervisor: Dr. Siddiqur Rahman Milon, Oklahoma State University</div>
      </div>
    </div>
    <blockquote class="abstract">
      <span class="label">Summary</span>
      An equation is linearization stable at a solution when every solution of its linearization is
      tangent to a genuine curve of exact solutions. For the vacuum Einstein equations the obstruction
      is governed by Killing fields. The thesis studies the corresponding problem for the Bach equation
      of conformal (Weyl) gravity, and conjectures that the obstruction space is isomorphic to the space
      of conformal Killing fields.
    </blockquote>

    <h2>Methods</h2>
    <p>Sobolev spaces and elliptic regularity; the Fredholm alternative and spectral theory of
    self-adjoint operators; the transverse-traceless decomposition of symmetric 2-tensors; Hodge theory;
    and the implicit function and submersion theorems on Banach manifolds.</p>

    <h2>Interests</h2>
    <ul class="tags">
      <li>Geometric analysis</li>
      <li>Constraint equations</li>
      <li>Linearization stability</li>
      <li>Conformal method &amp; gluing</li>
      <li>Lorentzian geometry</li>
      <li>Weyl &amp; conformal gravity</li>
      <li>Banach &amp; Fr&eacute;chet manifolds</li>
      <li>Symmetric spaces</li>
      <li>Clifford&ndash;Klein forms</li>
    </ul>"""

# ---- Left to the Reader: completed proofs from books -------------------------
# Each entry has a short overview and two PDFs in pdfs/:
#   pdfs/<slug>-notes.pdf      typeset notes        (+ pdfs/<slug>-notes.jpg, a cover image)
#   pdfs/<slug>-annotated.pdf  book pages + notes   (+ pdfs/<slug>-annotated.jpg)
# Status is "complete" or "attempt". Maths: \( ... \) inline, $$ ... $$ displayed.
# Entries appear on the page in the order of this list.
import os

AMR = "Abraham, Marsden &amp; Ratiu, <i>Manifolds, Tensor Analysis, and Applications</i>"
RUDIN = "Rudin, <i>Real and Complex Analysis</i>"
RUDIN_FA = "Rudin, <i>Functional Analysis</i>"
LAX = "Lax, <i>Linear Algebra and Its Applications</i>"
NOTES_STD = "Yellow boxes are my notes and green boxes my main work."

ENTRIES = [
    dict(
        anchor="plancherel-theorem",  # link: left-to-the-reader.html#plancherel-theorem
        slug="plancherel-theorem", status="complete",
        title="The Plancherel Theorem",
        short="Plancherel theorem",
        field="Functional analysis, Fourier analysis and measure theory",
        src=RUDIN_FA + ", Thm. 7.9 &middot; " + RUDIN + ", Chs. 1, 3 and 8 &middot; " + AMR + ", 2.1.5 &middot; 2025",
        overview=r"""
        <p>Theorem 7.9 of Rudin's <i>Functional Analysis</i> is the Plancherel theorem: the Fourier
        transform, first defined on the Schwartz space \(\mathscr{S}_n\), extends to a linear isometry
        \(\Psi\) of \(L^2(\mathbb{R}^n)\) onto \(L^2(\mathbb{R}^n)\). Rudin proves that
        \(\|\hat f\|_2=\|f\|_2\) on \(\mathscr{S}_n\) and leaves the rest to &ldquo;elementary metric
        space arguments&rdquo;. He also states without proof that \(\Psi f=\hat f\) for every
        \(f\in L^1\cap L^2\), and that Parseval's formula holds on all of \(L^2\). I proved all of these,
        connecting Chapters 2, 6 and 7 of <i>Functional Analysis</i> with Chapters 1, 3 and 8 of
        <i>Real and Complex Analysis</i>.</p>

        <p><b>Building \(\Psi\).</b> For \(f\in L^2\) I took Schwartz functions \(f_i\to f\). The
        transform keeps \(L^2\) norms on \(\mathscr{S}_n\), so the \(\hat f_i\) form a Cauchy sequence,
        and I defined \(\Psi f\) as its limit. I showed that the limit does not depend on the sequence,
        that \(\Psi\) is linear, continuous by the closed graph theorem, and unique, that it keeps norms,
        and that it is onto: every Schwartz function \(g\) is the transform of \(\Phi^3 g\), where
        \(\Phi\) is the transform on \(\mathscr{S}_n\) and \(\Phi^4=I\) by the inversion theorem.</p>

        <p><b>Parseval's formula on all of \(L^2\).</b> The polarization identity writes the inner
        product of \(L^2\) through four norms, and \(\Psi\) keeps each of them, so
        $$\int_{\mathbb{R}^n} f\,\overline{g}\,dm_n=\int_{\mathbb{R}^n}\hat f\,\overline{\hat g}\,dm_n
        \qquad (f,g\in L^2(\mathbb{R}^n)).$$</p>

        <p><b>\(\Psi f=\hat f\) on \(L^1\cap L^2\).</b> Rudin's reason is one sentence: \(\mathscr{S}_n\)
        is dense in \(L^2\) as well as in \(L^1\). Two things are hidden in it. One needs a single
        sequence of test functions that converges to \(f\) in both norms at once, and the two limits are
        of different kinds: in \(L^2\) the transforms converge to \(\Psi f\), while \(L^1\) convergence
        makes them converge uniformly to \(\hat f\). I compared the two along a subsequence that converges
        almost everywhere (Theorem 3.12 of <i>Real and Complex Analysis</i>).</p>

        <p><b>One sequence for both norms.</b> I truncated \(f\) to balls and mollified. The truncated
        functions are not continuous, so the uniform approximation I had did not apply to them. I proved
        \(\|u*\rho_\varepsilon\|_p\le\|u\|_p\) with Jensen's inequality and Fubini's theorem, and
        combined it with the density of \(C_c\) in \(L^p\).</p>""",
        used=r"the closed graph theorem, Fourier inversion on the Schwartz space, almost everywhere convergent subsequences (Rudin, Theorem 3.12), mollifiers, Jensen's inequality, Fubini's theorem, the density of \(C_c\) in \(L^p\).",
        notes_pages=8, notes_desc=NOTES_STD,
        ann_pages=15, ann_desc="Pages 188&ndash;189 of Rudin's <i>Functional Analysis</i>, the outline and proof I pasted in, and six pages of <i>Real and Complex Analysis</i>, all with my notes.",
    ),
    dict(
        anchor="invariant-sets-and-ftoc",  # link: left-to-the-reader.html#invariant-sets-and-ftoc
        slug="invariant-sets-ftoc", status="complete",
        title="Invariant Sets and the Fundamental Theorem of Calculus",
        short="Invariant sets and the FTOC",
        field="Dynamical systems and measure theory",
        src=AMR + ", Supplement 4.1B, Thm. 4.1.28 &middot; " + RUDIN + ", Ch. 7",
        overview=r"""
        <p>Theorem 4.1.28 of Abraham, Marsden and Ratiu, a criterion going back to Nagumo, says when a
        relatively closed set \(G\) is forward-invariant under the flow of a locally Lipschitz vector
        field \(X\) on a Banach space \(E\): exactly when
        $$\lim_{h\downarrow 0}\frac{d\big(x+hX(x),\,G\big)}{h}=0 \quad\text{locally uniformly on } G.$$
        The book proves it only for \(E=\mathbb{R}^n\) and passes quickly over its final step. I worked
        through the proof line by line and filled in both gaps.</p>

        <p><b>The Banach-space case.</b> The proof uses a point of \(G\) nearest to \(F_t(x)\), which
        exists in \(\mathbb{R}^n\) by compactness but may not exist in infinite dimensions. I replace it
        with an almost-nearest point \(y_h\) chosen for each step size, and make every estimate uniform
        over a neighbourhood, using the exponential Lipschitz bound on the flow and the integral form of
        an integral curve. This is exactly where the hypothesis has to be locally uniform rather than
        pointwise.</p>

        <p><b>From the Dini bound to Gronwall.</b> With \(\varphi(t)=d(F_t(x),G)\), the book goes from
        \(\limsup_{h\downarrow 0}\,\big(\varphi(t+h)-\varphi(t)\big)/h\le K\varphi(t)\) straight to
        Gronwall's inequality, which needs the fundamental theorem of calculus for a function not known
        to be differentiable. Using Chapter 7 of Rudin, I show that \(\varphi\) is absolutely continuous:
        after adding a linear term it is nondecreasing (a lemma I prove with the intermediate value
        theorem) and has bounded difference quotients, so it maps sets of measure zero to sets of measure zero (Lemma 7.25,
        Theorem 7.18). FTOC then holds (Theorem 7.20), and Gronwall gives \(\varphi\equiv 0\).</p>

        """,
        used=r"Lipschitz estimates for flows on Banach spaces, Dini derivatives, absolute continuity and the fundamental theorem of calculus for the Lebesgue integral (Rudin, Theorems 7.18 and 7.20, Lemma 7.25), Gronwall's inequality.",
        notes_pages=9, notes_desc="The full argument in both parts. Yellow boxes are my notes; green boxes connect the proof to Rudin.",
        ann_pages=4, ann_desc="Pages 228&ndash;229 of Abraham&ndash;Marsden&ndash;Ratiu and pages 146 and 153 of Rudin, with my notes in the margins.",
    ),
    dict(
        anchor="automorphisms-of-function-algebras",  # link: left-to-the-reader.html#automorphisms-of-function-algebras
        slug="automorphisms-function-algebras", status="complete",
        title="Automorphisms of Function Algebras: Smoothness in the Banach Case",
        short="Automorphisms of function algebras",
        field="Global analysis on Banach manifolds",
        src=AMR + ", Supplement 4.2C, Thm. 4.2.36",
        overview=r"""
        <p>Theorem 4.2.36 of Abraham, Marsden and Ratiu states that on a finite-dimensional, paracompact,
        second countable manifold \(M\), every algebra automorphism \(\alpha\) of the algebra
        \(\mathcal{F}(M)\) of smooth real functions is of the form \(\alpha(f)=f\circ\varphi\) for a unique
        diffeomorphism \(\varphi\) of \(M\). The book remarks that a similar theorem holds for Banach
        manifolds, and says only that the infinite-dimensional case proceeds in a similar way. I worked
        through the whole proof and proved the step that is not given: the smoothness of \(\varphi\) when
        \(M\) is a Banach manifold.</p>

        <p><b>Smoothness in the Banach case.</b> Writing \(\varphi\) in charts as \(B\), the hypothesis
        only gives that \(T\circ B\) is smooth for every continuous linear functional \(T\) on the model
        space \(E\). To show that \(B\) itself is smooth, I treated the difference quotients of \(B\) as
        elements of the bidual \(E^{**}\). The uniform boundedness principle turns the control for each
        functional into bounds in norm, and with the Hahn&ndash;Banach theorem and the completeness of \(E\)
        this gives a bounded G&acirc;teaux derivative. The same argument along convergent sequences shows
        that this derivative is continuous in the operator norm, so \(B\) is \(C^1\); repeating it at every
        order gives \(C^\infty\).</p>

        <p>I also filled in the smaller steps of the book's argument: why every nonzero homomorphism
        \(\mathcal{F}(M)\to\mathbb{R}\) is evaluation at a unique point (through maximal ideals), why
        \(\alpha(1)=1\), and why this lemma carries over to Banach manifolds when bounded functions are
        used.</p>""",
        used=r"the uniform boundedness principle, the Hahn&ndash;Banach theorem, the bidual \(E^{**}\), G&acirc;teaux and Fr&eacute;chet derivatives, maximal ideals of function algebras, bump functions on Banach manifolds.",
        notes_pages=6, notes_desc="The full argument. Yellow boxes are my notes; the green box is my proof of the Banach case.",
        ann_pages=4, ann_desc="Pages 254&ndash;257 of Abraham&ndash;Marsden&ndash;Ratiu, with my notes in the margins.",
    ),
    dict(
        anchor="measure-and-volume-integral",  # link: left-to-the-reader.html#measure-and-volume-integral
        slug="measure-volume-integral", status="complete", corrects=True,
        title="Measure and the Volume Integral",
        short="Measure and the volume integral",
        field="Measure theory on manifolds",
        src=AMR + ", &sect;8.1, Thm. 8.1.9, Props. 8.1.10&ndash;8.1.11 &middot; " + RUDIN + " &middot; 2026",
        overview=r"""
        <p>Section 8.1 of Abraham, Marsden and Ratiu defines the integral \(\int_M f\mu\) of a compactly
        supported function on a volume manifold \((M,\mu)\) and states that it comes from a unique measure
        \(m_\mu\) (Theorem 8.1.9). Existence is left to books on measure theory and uniqueness is only
        sketched. Propositions 8.1.10 and 8.1.11 then pass from continuous to integrable functions with only
        &ldquo;as in the proof of Theorem 8.1.9&rdquo; and &ldquo;by uniqueness&rdquo;, and the proof of
        8.1.11 ends with \(J_\mu F_t=1\) without an argument.</p>

        <p class="fix"><b>Correction to the book.</b> For the uniqueness in Theorem 8.1.9 the book takes smooth
        functions \(\varphi_n\) with compact support that decrease to the characteristic function \(C_U\) of an
        open set \(U\). Such a sequence cannot exist: \(\varphi_n\ge 1\) on \(U\) gives \(\varphi_n\ge 1\) on the
        closure of \(U\), while \(C_U=0\) on its boundary. I used \(\varphi_n\uparrow C_U\) instead, with the
        monotone convergence theorem.</p>

        <p><b>Connection with Rudin.</b> I showed that Theorem 8.1.9 is Rudin's Riesz representation theorem
        (Theorem 2.14) in this setting: a manifold is locally compact and Hausdorff,
        \(f\mapsto\int_M f\mu\) is a positive linear functional on \(C_c(M)\), and the measure obtained is
        regular and unique.</p>

        <p><b>The main lemma.</b> I proved the identity behind &ldquo;by uniqueness&rdquo;: if
        \(\int f\mu=\int(f\circ F)H\mu\) for every continuous \(f\) with compact support, where \(F\) is a
        homeomorphism and \(H\ge 0\) is continuous, then \(\int h\,dm_\mu=\int(h\circ F)H\,dm_\mu\) for every
        measurable \(h\ge 0\), and hence for every \(h\in L^1(m_\mu)\). The proof treats \(H\,dm_\mu\) as a new
        measure and uses monotone convergence, outer regularity and simple functions. The lemma gives
        Propositions 8.1.10 and 8.1.11, and from it I proved that \(J_\mu F_t=1\).</p>""",
        used=r"the Riesz representation theorem, regularity of Borel measures, Urysohn's lemma, the monotone convergence theorem, the change of variables formula for integrals on manifolds.",
        notes_pages=5, notes_desc=NOTES_STD,
        ann_pages=3, ann_desc="Pages 450&ndash;452 of Abraham&ndash;Marsden&ndash;Ratiu, with my notes in the margins.",
    ),
    dict(
        anchor="lusins-theorem",  # link: left-to-the-reader.html#lusins-theorem
        slug="lusin-theorem", status="attempt",
        title="Lusin&rsquo;s Theorem, and an Attempt to Improve Its Corollary",
        short="Lusin's theorem",
        field="Measure theory",
        src=RUDIN + ", &sect;1.17 and &sect;&sect;2.24&ndash;2.25 &middot; 2022, 2024&ndash;25",
        overview=r"""
        <p>Lusin's theorem says that a measurable function agrees with a continuous function outside a set
        of arbitrarily small measure, and its corollary gives continuous functions that converge to it
        almost everywhere. Rudin's proof is short and leaves many steps to the reader.</p>

        <p><b>The proof (2022).</b> I worked out every step. The main one is Rudin's unexplained claim that
        the functions \(2^n t_n\) are characteristic functions: \(2^n t_n(x)\) is the \(n\)-th binary digit
        of \(f(x)\). I also checked where the compact and open sets come from (the regularity in
        Theorem 2.14), why the sum of the bump functions is continuous with compact support (the
        Weierstrass M-test), how each special assumption is removed, and the Borel&ndash;Cantelli step in the
        corollary.</p>

        <p><b>The attempt (2024&ndash;25).</b> I tried to improve the corollary from convergence almost
        everywhere to convergence at every point, by choosing a subsequence with a transfinite diagonal
        argument. The attempt fails, and the stronger statement is false: a limit of continuous functions at
        every point is of Baire class one, and if a set \(E\) and its complement both have positive measure
        in every interval, then \(\chi_E\) is not equal almost everywhere to such a limit. The notes show
        where my argument breaks and what decides the question: an exceptional set of fewer than
        \(\mathfrak{s}\) points (the splitting number), in particular a countable one, always works, while a
        set of the size of the continuum can fail.</p>""",
        used=r"regularity of Borel measures, Urysohn's lemma, the Weierstrass M-test, the Borel&ndash;Cantelli lemma, transfinite diagonal arguments, Baire class one functions, the splitting number \(\mathfrak{s}\).",
        notes_pages=7, notes_desc="Yellow boxes are my notes and green boxes my main work; the orange box is my original 2024&ndash;25 attempt.",
        ann_pages=7, ann_desc="Pages 16 and 55&ndash;57 of Rudin with my notes, and pages of my working from 2022.",
    ),
    dict(
        anchor="continuous-extension-of-functions",  # link: left-to-the-reader.html#continuous-extension-of-functions
        slug="continuous-extension-ftoc", status="complete",
        title="Continuous Extension of Functions, and the Fundamental Theorem of Calculus",
        short="Continuous extension and the FTOC",
        field="Real analysis and calculus on Banach spaces",
        src=AMR + ", &sect;2.3, Thm. 2.3.11 &middot; " + RUDIN + " &middot; 2024",
        overview=r"""
        <p>Abraham, Marsden and Ratiu prove the fundamental theorem of calculus for functions with values in
        a Banach space (Theorem 2.3.11) in a few lines. I worked out the steps the proof leaves out: why
        part (ii) needs the derivative to extend continuously to the closed interval (the book's integral is
        defined only for continuous functions on a closed bounded interval), why \(t\mapsto\int_a^t g\) is
        continuous up to the endpoints, and how the Hahn&ndash;Banach theorem reduces the final
        &ldquo;elementary calculus&rdquo; to a real function with zero derivative.</p>

        <p><b>A question of my own.</b> This led me to ask when a bounded continuous function on \((a,b)\)
        with values in a Banach space extends continuously to \([a,b]\), and whether the extension is unique.
        I tried three approaches: Lipschitz bounds with Cauchy sequences, which works; Lusin's and Tietze's
        theorems from Rudin; and the Arzel&agrave;&ndash;Ascoli theorem. The last two do not work, and the
        notes show where they go wrong. The answer is that the extension exists exactly when the function has
        limits at \(a\) and \(b\), and it is then unique; the general version is Kuratowski's extension
        theorem.</p>""",
        used=r"the Hahn&ndash;Banach theorem, integrals of Banach-space-valued functions, Tietze's extension theorem, Lusin's theorem, the Arzel&agrave;&ndash;Ascoli theorem, Kuratowski's extension theorem.",
        notes_pages=7, notes_desc="Yellow boxes are my notes and green boxes my main work; orange boxes are my original attempts that failed.",
        ann_pages=3, ann_desc="Pages 72&ndash;73 of Abraham&ndash;Marsden&ndash;Ratiu with my notes, including my solutions to Exercises 2.3-1 and 2.3-5, continued on an extra page.",
    ),
    dict(
        anchor="evaluation-map-and-cr-norm",  # link: left-to-the-reader.html#evaluation-map-and-cr-norm
        slug="evaluation-map-cr-norm", status="complete", corrects=True,
        title=r"The Evaluation Map, and the \(C^r\) Norm on Function Spaces",
        short="The evaluation map and the Cʳ norm",
        field="Calculus on Banach spaces and function spaces",
        src=AMR + ", &sect;2.4, Thm. 2.4.20 and Exercise 2.4-8 &middot; 2024",
        overview=r"""
        <p>At the end of Section 2.4, Abraham, Marsden and Ratiu use the converse of Taylor's theorem to show
        that the evaluation map \(\mathrm{ev}(f,t)=f(t)\) on \(C^r\) maps of \(I=[0,1]\) is itself \(C^r\)
        (Theorem 2.4.20). On the way they state that \(C^r(I;E)\) is a Banach space, leaving it as
        Exercise 2.4-8, and that \(C^r(I;U)\) &ldquo;is checked to be open&rdquo;.</p>

        <p class="fix"><b>Corrections to the book.</b> The norm of \(C^r(I;E)\) as printed takes the maximum over
        \(1\le i\le r\), which gives only a seminorm (a constant map would have norm 0); it must run over
        \(0\le i\le r\). The formula for the remainder in the proof that the evaluation map is \(C^r\) is not
        multilinear as printed, and has to be corrected. And the second proof that \(D^rf(u)\) is symmetric
        cites Proposition 2.4.12, where the result it uses is the converse of Taylor's theorem.</p>

        <p><b>The space \(C^r(I;E)\).</b> I proved that \(C^r(I;E)\) is complete for the corrected norm, using uniform convergence of the derivatives, the integral form of the remainder and the
        converse of Taylor's theorem, and filled in the book's second proof that \(D^rf(u)\) is symmetric.
        My first proof that \(C^r(I;U)\) is open has a gap, which is marked; the notes give a short correct
        proof, using that the \(C^r\) norm bounds the distance between two functions at every point and that
        \(f(I)\) is at a positive distance from the complement of \(U\).</p>

        <p><b>The evaluation map.</b> I treated the case \(r=0\) and the limit that the book states, and
        observed that the converse of Taylor's theorem also needs the remainder to be continuous, which the
        book does not check. With the corrected formula for the
        remainder, continuity follows from the uniform continuity of
        \(D^r(f+g)\) and \(D^rg\) on \(I\).</p>""",
        used=r"Taylor's theorem and its converse, the integral form of the remainder, the symmetry of higher derivatives.",
        notes_pages=6, notes_desc="Yellow boxes are my notes and green boxes my main work; orange boxes are my original attempts that do not work as written.",
        ann_pages=3, ann_desc="Pages 90&ndash;91 of Abraham&ndash;Marsden&ndash;Ratiu, with my notes continued on an extra page.",
    ),
    dict(
        anchor="functional-derivatives-and-euler-lagrange",  # link: left-to-the-reader.html#functional-derivatives-and-euler-lagrange
        slug="functional-derivative-euler-lagrange", status="complete",
        title="Functional Derivatives and the General Euler&ndash;Lagrange Equation",
        short="Functional derivatives and Euler–Lagrange",
        field="Calculus of variations",
        src=AMR + ", Supplement 2.4C &middot; 2024",
        overview=r"""
        <p>Supplement 2.4C of Abraham, Marsden and Ratiu introduces pairings between Banach spaces, the
        functional derivative \(\delta f/\delta\varphi\) and the Euler&ndash;Lagrange equation. The book
        derives the equation only for a density with first derivatives in one variable; the case of \(n\)
        variables and the case of higher derivatives in one variable are obtained &ldquo;by a similar
        argument&rdquo; and &ldquo;by an analogous argument&rdquo;.</p>

        <p><b>The general equation.</b> I derived the Euler&ndash;Lagrange equation for a density that depends
        on all partial derivatives of \(\varphi\) up to any order \(p\), in \(n\) variables, which contains
        both cases of the book:
        $$\frac{\delta f}{\delta\varphi}=\frac{\partial F}{\partial\varphi}+\sum_{t=1}^{p}(-1)^t\sum_{i_1\le\cdots\le i_t}\frac{\partial^t}{\partial x^{i_1}\cdots\partial x^{i_t}}\left(\frac{\partial F}{\partial\big(\partial^t\varphi/\partial x^{i_1}\cdots\partial x^{i_t}\big)}\right).$$
        I differentiated under the integral and integrated each term by parts once for every derivative,
        using Stokes' formula on an \(n\)-cell, with variations that vanish on \(\partial\Omega\) together
        with their derivatives up to order \(p-1\).</p>

        <p>I also checked the facts about pairings (strong non-degeneracy implies weak, the Hahn&ndash;Banach
        step, reflexivity), proved that the \(L^2\) pairing on continuous functions is non-degenerate,
        computed the derivative of \(f(\varphi)=\int_\Omega\varphi^r\) with the omega lemma, and treated
        functions of several fields.</p>""",
        used=r"pairings and non-degeneracy, the Hahn&ndash;Banach theorem, reflexivity, differentiation under the integral sign, integration by parts with Stokes' formula on \(n\)-cells, the omega lemma.",
        notes_pages=5, notes_desc=NOTES_STD,
        ann_pages=8, ann_desc="Pages 93&ndash;99 of Abraham&ndash;Marsden&ndash;Ratiu, with my notes continued on an extra page.",
    ),
    dict(
        anchor="integral-curves-near-the-boundary",  # link: left-to-the-reader.html#integral-curves-near-the-boundary
        slug="integral-curves-boundary", status="complete",
        title="Integral Curves Near the Boundary of a Manifold",
        short="Integral curves near the boundary",
        field="Differential geometry (manifolds with boundary)",
        src=AMR + ", &sect;8.2 &middot; 2026",
        overview=r"""
        <p>On a manifold with boundary, Abraham, Marsden and Ratiu warn that integral curves of a vector field
        can run into the boundary in finite time, and add without proof that this does not happen when the
        vector field is tangent to \(\partial M\). I proved this claim.</p>

        <p><b>The proof.</b> Suppose an integral curve starting at an interior point \(p\) first reaches a
        boundary point \(b\) at time \(t\), with \(X\) tangent to \(\partial M\) near \(b\). In a chart
        \(\phi\) at \(b\), the flow map \(F_t\) sends an open neighbourhood of \(p\) into the half-space
        \(\{\lambda\ge 0\}\) and sends \(p\) to the boundary \(\{\lambda=0\}\). So
        \(\lambda\circ\phi\circ F_t\) has a minimum at \(p\), its derivative vanishes there, and
        \(D(\phi\circ F_t)(p)\) maps into the hyperplane \(\ker\lambda\). This is impossible, because \(F_t\)
        is a diffeomorphism. That the nearby flow lines stay in \(M\) follows from tangency and the uniqueness
        of integral curves, which needs \(X\) to be \(C^1\).</p>

        <p>The notes also show that curves starting on \(\partial M\) stay on \(\partial M\), and give
        examples: tangency at a single boundary point is not enough, a curve can reach \(\partial M\) with
        transversal velocity, and curves can approach \(\partial M\) without reaching it.</p>""",
        used=r"flows and the uniqueness of integral curves, charts of manifolds with boundary, a rank argument for the derivative of a diffeomorphism.",
        notes_pages=4, notes_desc=NOTES_STD,
        ann_pages=2, ann_desc="Pages 461&ndash;462 of Abraham&ndash;Marsden&ndash;Ratiu, with my notes in the margins.",
    ),
    dict(
        anchor="stokes-theorem-on-nonorientable-manifolds",  # link: left-to-the-reader.html#stokes-theorem-on-nonorientable-manifolds
        slug="stokes-nonorientable", status="complete", corrects=True,
        title="Stokes&rsquo; Theorem on Nonorientable Manifolds",
        short="Stokes' theorem on nonorientable manifolds",
        field="Differential geometry (integration on manifolds)",
        src=AMR + ", Supplement 8.2A &middot; 2026",
        overview=r"""
        <p>Stokes' theorem \(\int_M d\omega=\int_{\partial M}i^*\omega\) requires an orientation; on a
        nonorientable manifold there are no volume forms, and what can be integrated are densities.
        Supplement 8.2A of Abraham, Marsden and Ratiu replaces forms by twisted forms, which take values in
        the orientation line bundle \(\sigma(M)\), and states most of its steps without proof. I worked
        through all of them.</p>

        <p class="fix"><b>Correction to the book.</b> The book says that \(\sigma(M)\) is an orientable vector
        bundle when \(M\) is paracompact. This holds only for \(\sigma(M)\) as an \((n+1)\)-dimensional
        manifold, which I proved: its chart changes have Jacobian \(|\det D(\phi_i\circ\phi_j^{-1})|>0\). As a
        vector bundle, \(\sigma(M)\) is trivial exactly when \(M\) is orientable.</p>

        <p><b>The orientation bundle.</b> I proved both directions of &ldquo;\(\sigma(M)\) is trivial if and
        only if \(M\) is orientable&rdquo;, without assuming that \(M\) is connected.</p>

        <p><b>Twisted forms, the boundary and the Gauss theorem.</b> I showed that twisted forms are locally
        of the form \(\alpha\xi\), filled in the isomorphism \(\Phi\) between densities and twisted
        \(n\)-forms with a local formula for \(\Phi^{-1}\), made the boundary pull-back \(i^*\rho\) precise and
        derived its sign \((-1)^n\). The book says only that the corollaries go through; I proved the
        nonorientable Gauss theorem from the twisted Stokes theorem, using
        \((\operatorname{div}X)\rho=d(i_X\rho)\).</p>""",
        used=r"the orientation bundle and twisted forms, densities and their integration, Stokes' theorem on manifolds with boundary, orientability through positive Jacobians (Proposition 7.5.2), the divergence of a vector field.",
        notes_pages=7, notes_desc=NOTES_STD,
        ann_pages=4, ann_desc="Pages 466&ndash;469 of Abraham&ndash;Marsden&ndash;Ratiu, with my notes in the margins.",
    ),
    dict(
        anchor="grassmann-manifolds",  # link: left-to-the-reader.html#grassmann-manifolds
        slug="grassmann-manifolds", status="complete", corrects=True,
        title="Grassmann Manifolds, Finite and Infinite Dimensional",
        short="Grassmann manifolds",
        field="Differential geometry (Banach manifolds)",
        src=AMR + ", &sect;3.1 and Supplement 3.1A &middot; 2023",
        overview=r"""
        <p>The Grassmannian \(\mathbb{G}_n(\mathbb{R}^m)\) is the set of \(n\)-dimensional subspaces of
        \(\mathbb{R}^m\); its infinite-dimensional version \(\mathbb{G}(E)\) is the set of split subspaces of
        a Banach space \(E\). Abraham, Marsden and Ratiu only sketch the finite-dimensional case. In
        Supplement 3.1A they prove that \(\mathbb{G}(E)\) is a \(C^\infty\) Banach manifold, leaving many
        steps to the reader and ending with the claim that the proof shows that \(\mathbb{G}_n(E)\) and
        \(\mathbb{G}^n(E)\) are connected components.</p>

        <p class="fix"><b>Correction to the book.</b> This final claim does not follow from the preceding
        argument. I proved that \(\mathbb{G}_n(E)\), the \(n\)-dimensional subspaces, is open and closed in
        \(\mathbb{G}(E)\), hence a component once it is connected, and that \(\mathbb{G}^n(E)\), the
        \(n\)-codimensional subspaces, is open, closed and connected, hence a component.</p>

        <p><b>What else I proved.</b> The restricted projections used in the charts are continuous
        isomorphisms (by the closed graph theorem), and the graphs of linear maps are closed; the
        Grassmannian charts of \(\mathbb{RP}^n\) are the usual homogeneous charts; and
        \(\mathbb{G}_n(\mathbb{R}^m)\) is compact, because the set of orthonormal \(n\)-frames is closed and bounded (Heine&ndash;Borel).</p>

        <p>I also filled in the remaining steps of the book's chart and atlas proof. Some of my early
        attempts did not work; they are kept in the notes, each with the correct reason.</p>""",
        used=r"split subspaces of Banach spaces, the closed graph theorem, graph charts, connectedness through open and closed sets, compactness of the set of orthonormal frames.",
        notes_pages=6, notes_desc="Yellow boxes are my notes and green boxes my main work; orange boxes are early attempts that did not work, with the correct reasons.",
        ann_pages=17, ann_desc="Pages 131&ndash;135 of Abraham&ndash;Marsden&ndash;Ratiu with my notes, and twelve pages of my handwritten working.",
    ),
    dict(
        anchor="isolated-singularities",  # link: left-to-the-reader.html#isolated-singularities
        slug="isolated-singularities", status="complete",
        title="Isolated Singularities",
        short="Isolated singularities",
        field="Complex analysis",
        src=RUDIN + ", Def. 10.19 and Thms. 10.20&ndash;10.21 &middot; 2023",
        overview=r"""
        <p>Pages 210&ndash;211 of Rudin's <i>Real and Complex Analysis</i> concern a function \(f\) that is
        holomorphic in \(\Omega-\{a\}\), so that \(f\) has an isolated singularity at \(a\). Theorem 10.20
        says that if \(f\) is bounded near \(a\), it extends to a holomorphic function in \(\Omega\);
        Theorem 10.21 says that every isolated singularity is removable, a pole, or essential. I worked
        through these pages in July 2023.</p>

        <p><b>Removable singularities.</b> The proof of Theorem 10.20 puts \(h(z)=(z-a)^2f(z)\) and says only
        that the boundedness of \(f\) gives \(h'(a)=0\). I wrote out the estimate: if \(|f|\le M\) near \(a\),
        the difference quotient of \(h\) at \(a\) has absolute value \(|v|\,|f(a+v)|\le M|v|\), which tends to
        \(0\). From this I read off why the power series of \(h\) starts at \((z-a)^2\) and why \(f(a)=c_2\)
        gives the holomorphic extension.</p>

        <p><b>Poles.</b> Rudin says it is clear that \(|f(z)|\to\infty\) at a pole. I proved it: \(f\) minus
        its principal part \(P\) has a removable singularity, so it is bounded near \(a\), say by \(K\), while
        \(|P(z)|\to\infty\); hence \(|f(z)|\ge|P(z)|-K\to\infty\). I also explained each step of the proof of
        Theorem 10.21, including how \(c_k=b_{m-k}\) comes out, and gave an example of subtracting a
        principal part.</p>

        <p>Before the proof of Theorem 10.21, I also asked whether a holomorphic function could be infinite
        at a point, and tried to show that it cannot with an argument along polygonal paths. The question
        does not arise, since a holomorphic function is complex-valued by definition: finite at every point,
        though not necessarily bounded. The notes keep this attempt, and state what the path argument does
        prove, the estimate \(|f(p)-f(q)|\le M\sum_i|p_i-p_{i-1}|\).</p>""",
        used=r"power series of holomorphic functions, principal parts at a pole, the mean value inequality along polygonal paths.",
        notes_pages=7, notes_desc="Yellow boxes are my notes and green boxes my main work; orange boxes are my first attempts, with what was wrong in them.",
        ann_pages=4, ann_desc="Pages 210&ndash;211 of Rudin with my notes, and two inserted pages with a ProofWiki proof and my notes on it.",
    ),
    dict(
        anchor="vector-fields-as-derivations",  # link: left-to-the-reader.html#vector-fields-as-derivations
        slug="vector-fields-derivations", status="complete",
        title="Vector Fields as Derivations",
        short="Vector fields as derivations",
        field="Differential geometry",
        src=AMR + ", &sect;4.2, Prop. 4.2.15 and Thm. 4.2.16 &middot; 2025",
        overview=r"""
        <p>A vector field \(X\) acts on functions by the Lie derivative \(\mathcal{L}_Xf=df\cdot X\), and
        \(\mathcal{L}_X\) is a derivation: it is linear and satisfies the product rule. Pages 242&ndash;243
        of Abraham, Marsden and Ratiu answer two questions. Does \(\mathcal{L}_X\) determine \(X\)
        (Proposition 4.2.15)? And in the smooth case, is every derivation of the form \(\mathcal{L}_X\)
        (Theorem 4.2.16, the Derivation Theorem)?</p>

        <p><b>\(\mathcal{L}_X\) determines \(X\).</b> The proof of 4.2.15 works point by point, so
        \(\mathcal{L}_Xf=0\) for all \(f\) implies \(X=0\) for a vector field of any smoothness. I showed
        that it does not matter which test functions are used, as long as Corollary 4.2.14 can produce them,
        and that real-valued ones are enough. Parts (i) and (ii) of the proposition are a trade-off: global
        test functions need bump functions, and so a model space with a \(C^r\) norm, while asking for
        \(\mathcal{L}_Xf=0\) on every open set removes that condition.</p>

        <p><b>The vector field of a derivation.</b> I wrote the key formula (4.2.7) without coordinates:
        for a derivation \(\theta\) and a chart \(\varphi\) at \(m\), with \(a=\varphi(m)\),
        $$X(m)=T_a\varphi^{-1}\cdot(\theta\varphi)(m),$$
        that is, \(\theta\) applied to the chart and brought back to \(T_mM\). I showed that this does not
        depend on the chart and that it is unique by 4.2.15, and noted why part (ii) of the theorem needs
        derivations of \(C^\infty(M,\mathbf{F})\) for every Banach space \(\mathbf{F}\). In the \(C^r\)
        case I explained why a derivation from \(C^r\) to \(C^{r-1}\) functions gives a vector field that is
        only \(C^{r-2}\), and why it is still unique. Together, the two results say that vector fields and
        derivations are the same thing in the smooth case; for \(C^r\) manifolds two derivatives are
        lost.</p>""",
        used=r"Lie derivatives, bump functions on Banach manifolds (Corollary 4.2.14), the Hahn&ndash;Banach theorem, locality of derivations, tangent maps of charts.",
        notes_pages=5, notes_desc=NOTES_STD,
        ann_pages=2, ann_desc="Pages 242&ndash;243 of Abraham&ndash;Marsden&ndash;Ratiu, with my notes in the margins.",
    ),
    dict(
        anchor="stiefel-manifolds-and-orthogonal-group",  # link: left-to-the-reader.html#stiefel-manifolds-and-orthogonal-group
        slug="stiefel-manifolds", status="complete", corrects=True,
        title="Stiefel Manifolds and the Orthogonal Group",
        short="Stiefel manifolds and the orthogonal group",
        field="Differential geometry and Lie groups",
        src=AMR + ", &sect;3.5, examples after Thm. 3.5.4 &middot; 2025",
        overview=r"""
        <p>Pages 177&ndash;178 of Abraham, Marsden and Ratiu use the submersion theorem (Theorem 3.5.4) to
        show that four sets are submanifolds: the sphere \(S^n\subset\mathbb{R}^{n+1}\), the maps of rank
        \(k\) in \(L(\mathbb{R}^m,\mathbb{R}^n)\) (the Stiefel manifold), the orthogonal group \(O(n)\),
        and the orthonormal \(k\)-tuples in \(\mathbb{R}^n\) (the orthogonal Stiefel manifold). The
        arguments are short, and I filled in what each step needs.</p>

        <p class="fix"><b>Correction to the book: the orthogonal Stiefel manifold.</b> For the orthonormal
        \(k\)-tuples, the book defines \(f:O(n)\to O(n-k)\) by removing the first \(k\) rows and columns of
        \(Q\), and takes \(f^{-1}(0)\). This does not work: the smaller matrix need not be orthogonal, and \(0\)
        is not even in \(O(n-k)\). I gave my own proof that the orthonormal \(k\)-tuples form a compact
        submanifold of \(L(\mathbb{R}^n,\mathbb{R}^n)\) of dimension \(nk-k(k+1)/2\), using
        \(f([A\;B])=(B,A^TA)\) in the same way as for the Stiefel manifold below, and related it to the
        quotient \(O(n)/O(n-k)\).</p>

        <p><b>The Stiefel manifold.</b> The proof uses the set \(U\) of block matrices
        \(\begin{bmatrix}x&amp;y\\z&amp;v\end{bmatrix}\) with \(x\) invertible, and says only that it is
        open. I proved this: if \(B\) is close to \(A\) in operator norm, its top-left block \(x'\) is close
        to \(x\), and with \(\epsilon=\|x^{-1}\|^{-1}/2\) every such \(x'\) is invertible. The book says
        that \(f=v-zx^{-1}y\) is a submersion because \(v\mapsto v-zx^{-1}y\) is a diffeomorphism for fixed
        \(x,y,z\). I proved that \(f\) is \(C^\infty\) and computed its full derivative,
        $$Df\cdot e=v'-z'x^{-1}y+zx^{-1}x'x^{-1}y-zx^{-1}y',$$
        which is onto already through \(v'\), and whose kernel splits.</p>

        <p>I also explained the smaller steps, among them the derivative of \(QQ^T\), the dimension of
        \(O(n)\), and why \(O(n)\) is compact.</p>""",
        used=r"the submersion theorem and split kernels, openness of the invertible operators, the derivative of matrix inversion, the derivative of \(Q\mapsto QQ^T\) into \(\mathrm{sym}(n)\), compactness of \(O(n)\), the quotient \(O(n)/O(n-k)\).",
        notes_pages=6, notes_desc="Yellow boxes are my notes and green boxes my main work; orange boxes show what does not work.",
        ann_pages=2, ann_desc="Pages 177&ndash;178 of Abraham&ndash;Marsden&ndash;Ratiu, with my notes in the margins.",
    ),
    dict(
        anchor="method-of-characteristics",  # link: left-to-the-reader.html#method-of-characteristics
        slug="method-of-characteristics", status="complete",
        title="The Method of Characteristics",
        short="The method of characteristics",
        field="Partial differential equations",
        src=AMR + ", Supplement 4.2B and Example 4.2.35 &middot; 2026",
        overview=r"""
        <p>Supplement 4.2B of Abraham, Marsden and Ratiu solves a first-order quasi-linear equation
        $$\sum_{i=1}^{n}X^i(x,f)\,\frac{\partial f}{\partial x^i}=Y(x,f)$$
        on \(\mathbb{R}^n\) by flowing an initial \((n-1)\)-dimensional manifold
        \(\Gamma\subset\mathbb{R}^{n+1}\) along the characteristic vector field
        \(Z=\sum_i X^i\,\partial/\partial x^i+Y\,\partial/\partial f\); the swept-out set \(S\) is the graph
        of the solution. The book states each of the key facts in a sentence.</p>

        <p><b>Why \(S\) is \(n\)-dimensional.</b> The book says that, because \(Z\) is never tangent to
        \(\Gamma\), the flow drags \(\Gamma\) into an \(n\)-dimensional manifold. I wrote \(S\) as the image
        of \(H(t_1,\dots,t_{n-1},t)=F_t(G(t_1,\dots,t_{n-1}))\) and proved that \(DH\) has rank \(n\) at
        every point, not only on \(\Gamma\): the flow carries \(Z\) to itself,
        \((DF_{t'})^{-1}Z(F_{t'}(p))=Z(p)\), so a tangency anywhere on \(S\) would give a tangency on
        \(\Gamma\). I also showed why the book's non-tangency matrix has rank \(n\).</p>

        <p><b>Why the graph solves the equation.</b> The book says that \(Z\) is perpendicular to the normal
        \((\partial f/\partial x^1,\dots,\partial f/\partial x^n,-1)\). I wrote the graph as the level set
        \(\pi^{-1}(0)\) of \(\pi(x,z)=f(x)-z\): \(0\) is a regular value, the tangent space of \(S\) is
        \(\ker D\pi\), and \(Z\) being tangent to \(S\) means \(D\pi\cdot Z=0\), which is exactly the
        equation. I also sorted out which of the sets are submanifolds (\(\Gamma\), given by an injective
        immersion, is in general only an immersed manifold), and filled in the inverse function theorem step
        that gives \(f\) implicitly and the steps of Example 4.2.35.</p>""",
        used=r"flows of vector fields (a flow carries its vector field to itself), immersions and embeddings, the regular value theorem, the inverse function theorem.",
        notes_pages=4, notes_desc=NOTES_STD,
        ann_pages=3, ann_desc="Pages 252&ndash;254 of Abraham&ndash;Marsden&ndash;Ratiu, with my notes in the margins.",
    ),
    dict(
        anchor="poisson-brackets-and-symplectic-maps",  # link: left-to-the-reader.html#poisson-brackets-and-symplectic-maps
        slug="poisson-brackets-symplectic-maps", status="complete", corrects=True,
        title="Poisson Brackets and Symplectic Maps",
        short="Poisson brackets and symplectic maps",
        field="Symplectic geometry",
        src=AMR + ", &sect;9.1, Prop. 9.1.10 and Cor. 9.1.11 &middot; 2026",
        overview=r"""
        <p>On a symplectic manifold \((P,\omega)\) every local function \(f\) has a Hamiltonian vector field
        \(X_f\), given by \(i_{X_f}\omega=df\), and the Poisson bracket of two local functions is
        \(\{f,g\}=\omega(X_f,X_g)\). Pages 536&ndash;537 of Abraham, Marsden and Ratiu compute \(\{f,g\}\)
        with Lie derivatives and prove Proposition 9.1.10: for a diffeomorphism \(\varphi:P_1\to P_2\),
        being symplectic, preserving Poisson brackets, and preserving Hamilton's equations are the same
        thing. Corollary 9.1.11 generalizes conservation of energy. The book gives each step in a line.</p>

        <p class="fix"><b>Correction to the book.</b> Since \(\{f,g\}=-L_{X_f}g\), the two pull-back lines on
        p. 536 need a minus sign, which the book leaves out; I added it on the page. The comparison of the two
        lines does not change.</p>

        <p><b>What preserving Hamilton's equations means.</b> The book says that
        \(\varphi^*X_f=X_{\varphi^*f}\) means that \(\varphi\) preserves Hamilton's equations. I worked out
        what this says: if \(G_t\) is the flow of \(X_{\varphi^*f}\) on \(P_1\) and \(F_t\) the flow of
        \(X_f\) on \(P_2\), then \(t\mapsto\varphi(G_t(q))\) is an integral curve of \(X_f\) through \(\varphi(q)\), and by uniqueness of integral curves \(F_t\circ\varphi=\varphi\circ G_t\). So \(\varphi\) carries the solutions of Hamilton's
        equations for \(f\circ\varphi\) to the solutions for \(f\); I also wrote this in canonical
        coordinates.</p>

        <p><b>Symplectic maps.</b> I wrote out why \(\varphi\) is symplectic if and only if
        \(\varphi^*X_f=X_{\varphi^*f}\) for all local \(f\), in both directions, from
        \(i_{X_{\varphi^*f}}\omega_1=i_{\varphi^*X_f}\varphi^*\omega_2\), the fact that every tangent
        vector of \(P_1\) is the value of some \(X_{\varphi^*f}\), and the nondegeneracy of \(\omega_1\). I
        also explained why \(L_{X_f}g=i_{X_f}dg\) (Cartan's formula), what preserving the bracket means, and
        how the second equality of Corollary 9.1.11 follows from Proposition 9.1.10 and conservation of
        energy.</p>""",
        used=r"Hamiltonian vector fields, Cartan's formula, pull-backs of forms and vector fields, uniqueness of integral curves, canonical coordinates, conservation of energy.",
        notes_pages=4, notes_desc=NOTES_STD,
        ann_pages=2, ann_desc="Pages 536&ndash;537 of Abraham&ndash;Marsden&ndash;Ratiu with my notes, and three handwritten pages pasted onto them.",
    ),
    dict(
        anchor="holder-spaces-are-banach",  # link: left-to-the-reader.html#holder-spaces-are-banach
        slug="holder-spaces-banach", status="complete",
        title=r"The H&ouml;lder Space \(C^{k,\gamma}(\bar U)\) Is a Banach Space",
        short="Hölder spaces are Banach spaces",
        field="Functional analysis and partial differential equations",
        src="Evans, <i>Partial Differential Equations</i>, &sect;5.1, Thm. 1 &middot; " + AMR + ", p. 90 &middot; 2025",
        overview=r"""
        <p>In Section 5.1 of Evans' <i>Partial Differential Equations</i>, Theorem 1 says that the
        H&ouml;lder space \(C^{k,\gamma}(\bar U)\) is a Banach space with the norm
        $$\|u\|_{C^{k,\gamma}(\bar U)}=\sum_{|\alpha|\le k}\|D^\alpha u\|_{C(\bar U)}
        +\sum_{|\alpha|=k}[D^\alpha u]_{C^{0,\gamma}(\bar U)},$$
        and leaves the proof as an exercise (Problem 1). I proved it.</p>

        <p><b>The proof.</b> A Cauchy sequence in \(C^{k,\gamma}(\bar U)\) is also Cauchy in
        \(C^k(\bar U)\), which is complete (p. 90 of Abraham, Marsden and Ratiu), so it converges to some
        \(u\), with all derivatives up to order \(k\) converging uniformly. For each derivative
        \(f=D^\alpha u\) of order \(k\), I showed that the H&ouml;lder seminorms of the \(f_n=D^\alpha u_n\)
        are bounded and that \(f\) has a finite H&ouml;lder seminorm.</p>

        <p><b>Convergence in the H&ouml;lder seminorm.</b> The last step is that \(f_n\to f\) in the
        seminorm. The answers on Mathematics Stack Exchange did not argue this step correctly, so I posted
        <a href="https://math.stackexchange.com/a/5101952/684764" target="_blank" rel="noopener">my own
        answer</a>. The seminorm is a supremum over pairs \(x\ne y\), and uniform convergence alone says
        nothing about \(|(f_n-f)(x)-(f_n-f)(y)|/|x-y|^\gamma\) when \(x\) and \(y\) are close: the Cauchy condition
        controls all pairs at once, while uniform convergence controls one pair at a time. Fixing the pair
        first and combining the two gives a contradiction if \([f_n-f]\) tended to some \(r>0\).</p>""",
        links=[("My answer on Mathematics Stack Exchange", "https://math.stackexchange.com/a/5101952/684764")],
        used=r"the completeness of \(C^k(\bar U)\) (Abraham, Marsden and Ratiu, p. 90), H&ouml;lder seminorms.",
        notes_pages=4, notes_desc=NOTES_STD,
        ann_pages=2, ann_desc="My answer on Mathematics Stack Exchange, and the page of Evans with Theorem 1 and my notes.",
    ),
    dict(
        anchor="orientation-and-the-double-covering",  # link: left-to-the-reader.html#orientation-and-the-double-covering
        slug="orientation-double-covering", status="complete", corrects=True,
        title="Orientation and Volume Manifolds, and the Orientable Double Covering",
        short="Orientation and the double covering",
        field="Differential geometry (orientation and covering spaces)",
        src=AMR + ", &sect;7.5, Props. 7.5.2 and 7.5.7 &middot; 2026",
        overview=r"""
        <p>Section 7.5 of Abraham, Marsden and Ratiu defines volume forms and orientation. Proposition 7.5.2
        says that a manifold \(M\) is orientable if and only if it has an atlas whose overlap maps have
        positive Jacobian determinant (the converse for paracompact \(M\)), and Proposition 7.5.7 that, for a connected \(M\), its orientable double covering \(\tilde M\) is connected if and only if \(M\) is not orientable. The book
        leaves the computations and several checks to the reader. I wrote them out, corrected a formula, and
        went one step further than the book.</p>

        <p class="fix"><b>Correction to the book.</b> In the converse of 7.5.2(ii) the volume form is glued
        with a partition of unity, \(\mu=\sum_i g_i\mu_i\) with \(\mu_i=\varphi_i^*(dx^1\wedge\cdots\wedge
        dx^n)\). The book's displayed formula for \(\mu(m)\) leaves out the \(g_i\) and counts the term
        \(\mu_{i_0}(m)\) once for each \(k=1,\dots,N\) instead of once in all:
        $$\text{book:}\quad\mu(m)=\sum_{k=0}^{N}\mu_{i_k}(m)=\Big\{\sum_{k=1}^{N}\big(1+a_{i_ki_0}(m)\big)\Big\}\,\mu_{i_0}(m).$$
        My note has the correct sum, a positive multiple of \(\mu_i(m)\):
        $$\text{corrected:}\quad\mu(m)=\Big(\sum_{k}g_{i_k}(m)\,a_{i_k i}(m)\Big)\,\mu_i(m)\qquad(a_{ii}=1),$$
        which also shows that every chart of the atlas is positively oriented for \(\mu\).</p>

        <p><b>The overlap formula, derived.</b> The book states that the overlap maps carry
        \(dx^1\wedge\cdots\wedge dx^n\) to \((f_i/f_j)\,dx^1\wedge\cdots\wedge dx^n\), where
        \((\varphi_i)_*\mu=f_i\,dx^1\wedge\cdots\wedge dx^n\). I derived it from the rule that a linear map
        pulls an \(n\)-form back by its determinant: the push-forward of \(dx^1\wedge\cdots\wedge dx^n\) by a
        chart is \(\det D(\varphi_i^{-1})\) times it, so \((\varphi_j^{-1})_*(dx^1\wedge\cdots\wedge
        dx^n)=\mu/f_j\) and \((\varphi_i)_*(\mu/f_j)=(f_i/f_j)\,dx^1\wedge\cdots\wedge dx^n\). I also showed
        how a reflection \(R\) turns \(f_i\) into \(-(f_i\circ R)\).</p>

        <p><b>Beyond the book: overlap maps of determinant 1.</b> Once \(f_i>0\), I changed each chart by
        $$h^{-1}(x)=\Big(\int_0^{x^1}f_i(t,x^2,\dots,x^n)\,dt,\;x^2,\dots,x^n\Big),$$
        whose Jacobian determinant is \(f_i\) by the fundamental theorem of calculus. By the change of
        variables for \(n\)-forms, \(\mu\) is then exactly \(dx^1\wedge\cdots\wedge dx^n\) in every chart, so
        every overlap map has Jacobian determinant 1.</p>

        <p><b>What the connected charts are for.</b> The book takes the chart images connected so that each
        \(f_i\) has one sign. I noticed that (ii) only needs \(f_i\) and \(f_j\) to have the same sign where
        the charts overlap, so the signs may differ on different components of \(M\), and in the end the
        chart domains need not be connected.</p>

        <p><b>The double covering.</b> The book says that \(\tilde M\) is orientable &ldquo;since the atlas
        formed by the charts \((U^\pm,\varphi^\pm)\) is orientable&rdquo;. I showed why: in a chart
        \(\psi^-=A\circ\psi\) the orientation-reversing \(A\) makes \((A\circ\psi)^*\omega\) a negative
        multiple of \(\psi^*\omega\), which cancels the minus sign in the definition of \(U^-\), so all the
        charts at a point pull \(\omega\) back into the same class and the converse of 7.5.2(ii) applies. For
        Proposition 7.5.7 the book gets the direction &ldquo;\(\tilde M\) connected \(\Rightarrow\) \(M\)
        nonorientable&rdquo; from Proposition 7.5.4 in one sentence. I proved it directly: a volume form
        \(\mu\) splits \(\tilde M\) into \(P=\{(u,[\mu_u])\}\) and \(Q=\{(u,[-\mu_u])\}\), which are disjoint
        and, by the continuity of \(\mu\) in the charts, open. This direction does not need \(M\) to be
        connected.</p>""",
        used=r"pull-backs of \(n\)-forms and the Jacobian determinant, change of variables for \(n\)-forms, partitions of unity on paracompact manifolds, covering maps.",
        notes_pages=7, notes_desc=NOTES_STD,
        ann_pages=4, ann_desc="Pages 434&ndash;437 of Abraham&ndash;Marsden&ndash;Ratiu with my notes.",
    ),
    dict(
        anchor="partitions-of-unity",  # link: left-to-the-reader.html#partitions-of-unity
        slug="partitions-of-unity", status="complete", corrects=True,
        title="Partitions of Unity",
        short="Partitions of unity",
        field="General topology and differential geometry",
        src=AMR + ", &sect;6.5, Props. 6.5.5&ndash;6.5.6 and Thm. 6.5.7 &middot; 2026",
        overview=r"""
        <p>Section 6.5 of Abraham, Marsden and Ratiu shows that second-countable, locally compact Hausdorff
        spaces are paracompact (6.5.5), that paracompact spaces are normal (6.5.6), and that a
        second-countable manifold admits partitions of unity (6.5.7). The proofs are sketches. I wrote out
        every step the book leaves to the reader, and found what the last proof is missing.</p>

        <p class="fix"><b>Correction to the book.</b> In the proof of 6.5.7 the book only asks for a nonzero
        \(h_i\ge 0\) with support in \(V_i\), and sets \(g_i=h_i/\sum_j h_j\). That is not enough:
        \(\sum_j h_j\) can vanish at a point, and then \(g_i\) is not defined. The proof needs \(h_i=1\) on
        the smaller sets \(V_i'=\varphi_i^{-1}(D_1(0))\), and needs these smaller sets to cover \(M\). Then
        every point has some \(h_i=1\), so \(\sum_j h_j>0\) and \(\sum_i g_i=1\).</p>

        <p><b>Why the refinement in 6.5.5 is locally finite.</b> The book exhausts the space by open sets
        \(U_n\) with compact closures, covers each compact ring \(K_n=\mathrm{cl}(U_n)\setminus U_{n-1}\) by
        finitely many open sets, and says that their union &ldquo;yields the desired refinement&rdquo;. I
        proved that it is locally finite: the sets chosen for \(K_n\) lie in \(U_{n+1}\) and miss
        \(\mathrm{cl}(U_{n-2})\), so the set that contains a point of \(K_t\) meets no set of the rings
        \(K_{t+3},K_{t+4},\dots\), and the rings up to \(K_{t+2}\) give only finitely many sets. I also
        showed where the countable cover comes from (Lindel&ouml;f's lemma) and why each \(K_n\) is
        compact.</p>

        <p><b>Paracompact spaces are normal: the case left to the reader.</b> The book proves regularity and
        leaves the case of two disjoint closed sets to the reader. I proved it: regularity at every point of
        \(A\) gives a locally finite refinement and an open set \(P\supset A\), and shrinking finitely many
        times at every point of \(B\) gives an open set \(Q\supset B\) with \(P\cap Q=\varnothing\).</p>

        <p><b>The charts of Theorem 6.5.7.</b> The book says that the proof of 6.5.5 &ldquo;shows&rdquo; a
        locally finite refinement by charts \((V_i,\varphi_i)\) with \(\varphi_i(V_i)\) the disk of radius 3
        and the sets \(\varphi_i^{-1}(D_1(0))\) covering \(M\). I built it: I rescaled a chart around each
        point onto the disk of radius 3 and took finitely many for each ring \(K_n\), as in 6.5.5.</p>

        <p><b>Beyond the book.</b> The last step uses only such a refinement and bump functions equal to 1
        on the sets \(V_i'\). So it works in the same way on any paracompact Hausdorff manifold, also one
        modelled on a Banach space with a \(C^r\) norm (Lemma 4.2.13), once such a refinement and such functions are
        given.</p>""",
        used=r"Lindel&ouml;f's lemma, exhaustion by compact sets, regularity and normality of paracompact spaces, bump functions on manifolds (Lemma 4.2.13).",
        notes_pages=6, notes_desc=NOTES_STD,
        ann_pages=3, ann_desc="Pages 372&ndash;374 of Abraham&ndash;Marsden&ndash;Ratiu with my notes.",
    ),
    dict(
        anchor="rodrigues-formula-and-so3-as-rp3",  # link: left-to-the-reader.html#rodrigues-formula-and-so3-as-rp3
        slug="rodrigues-so3-rp3", status="complete",
        title=r"Rodrigues’ Formula, and \(SO(3)\) as \(\mathbb{RP}^3\)",
        short="Rodrigues' formula and SO(3) as RP³",
        field="Lie groups and differential geometry",
        src=AMR + ", &sect;5.2, (5.2.8)&ndash;(5.2.11) and Prop. 5.2.10 &middot; 2025",
        overview=r"""
        <p>Section 5.2 of Abraham, Marsden and Ratiu derives Rodrigues' formula for \(\exp\hat v\) and proves
        that the rotation group \(SO(3)\) is diffeomorphic to \(\mathbb{RP}^3\) (Proposition 5.2.10). The
        proof sends a point \(w\) of the closed unit ball \(D\) to the rotation \(\exp(\pi\hat w)\) about
        \(w\) by the angle \(\pi\|w\|\), which gives a smooth bijection from \(D'\), the ball with antipodal
        points of its boundary identified, onto \(SO(3)\). The book calls the smoothness of the inverse
        &ldquo;a straightforward exercise&rdquo;. The work is near the boundary of \(D\), where the angle is
        \(\pi\) and the local inverse of \(\exp\) at 0 does not apply. I proved it with quaternions.</p>

        <p><b>The inverse is smooth, by quaternions.</b> I moved the question to the centre of \(D\): the
        rotations near \(g=\exp(\pi\hat w_g)\) are \(\exp(\pi\hat w_g)\exp(\pi\hat w)\) with \(w\) near 0,
        and each of them is \(\exp(\pi\hat w')\) for one \(w'\in D'\). What has to be shown is that \(w'=g''(w)\) depends smoothly on \(w\). Composing rotations by the Hamilton product of their unit quaternions, I
        wrote the quaternion of the product explicitly in terms of \(w_g\) and \(w\). It is \(\pm\) the
        quaternion of \(w'\), the sign being exactly the identification of antipodal points, and it is
        \(C^r\) in \(w\), also at \(w=0\), because \(\sin(\pi t/2)/t\) is an even smooth function.</p>

        <p><b>The derivative of \(\exp\) is invertible on all of \(D'\).</b> Differentiating
        \(\exp\big(\pi\,\widehat{g''(w)}\big)=\exp(\pi\hat w_g)\exp(\pi\hat w)\) at \(w=0\) and taking
        determinants, the right side is invertible (a left translation, \(D\exp\) at 0 and the hat map), so
        \(D\exp(\pi\hat w_g)\) is invertible for every \(w_g\in D'\). A continuous bijection from the compact
        \(D'\) onto the Hausdorff \(SO(3)\) is a homeomorphism, and the inverse function theorem makes it a
        diffeomorphism.</p>

        <p><b>A failed first attempt, kept.</b> The implicit function theorem gave the dependence the wrong
        way round, \(w\) as a \(C^r\) function of \(w'\). The notes keep this attempt, in an orange box.</p>

        <p><b>Smaller steps.</b> Where the matrix \(\mathbf n\otimes\mathbf n\) in the second form of
        Rodrigues' formula comes from (it is \(\langle\mathbf n,\cdot\rangle\,\mathbf n\), with entries
        \(n^in^j\)), why \(A(P)=P\) in Euler's theorem, and how the equator of the upper hemisphere of
        \(S^3\) comes from the boundary of \(D\).</p>""",
        used=r"the exponential map of a Lie group and left translations, unit quaternions and the Hamilton product, the implicit and inverse function theorems.",
        notes_pages=6, notes_desc="Yellow boxes are my notes and green boxes my main work; the orange box is my first attempt, which failed.",
        ann_pages=4, ann_desc="Pages 311&ndash;313 of Abraham&ndash;Marsden&ndash;Ratiu with my notes, and a page on quaternions with my proof below it.",
    ),
    dict(
        anchor="direct-sums-and-banach-isomorphism-theorem",  # link: left-to-the-reader.html#direct-sums-and-banach-isomorphism-theorem
        slug="direct-sums-banach-isomorphism", status="complete",
        title="Direct Sums and the Banach Isomorphism Theorem",
        short="Direct sums and the Banach isomorphism theorem",
        field="Functional analysis",
        src=AMR + ", &sect;&sect;2.1&ndash;2.2, Def. 2.1.14 and Thms. 2.2.15&ndash;2.2.19 &middot; 2024",
        overview=r"""
        <p>The direct sum of Banach spaces confused me in Abraham, Marsden and Ratiu. The book writes
        \(E\oplus F\) for the product \(E\times F\) (p. 42); Definition 2.1.14 calls a closed subspace \(F\)
        split if \(E=F\oplus G\) for a closed subspace \(G\); and only after Banach's isomorphism theorem
        (2.2.16, p. 62) does it say that an algebraic direct sum of closed subspaces gives \(E=F\oplus G\). I
        worked out how these fit together, and wrote out the proofs that the book leaves to the reader on
        pp. 47 and 62.</p>

        <p><b>What \(\oplus\) means, and when a subspace splits.</b> In the book \(F\oplus G\) is \(F\times G\)
        with the product topology, while an algebraic direct sum only says that every element of \(E\) is
        \(f+g\) in exactly one way. I proved that for closed subspaces of a Banach space the two are the same:
        the addition map \((f,g)\mapsto f+g\) is a continuous linear bijection from the Banach space
        \(F\times G\) onto \(E\), so Banach's isomorphism theorem makes it a homeomorphism. So \(E\) splits if
        and only if it is the algebraic direct sum of closed \(F\) and \(G\). I also showed that a linear
        homeomorphism \(A\) carries \(F\oplus G\) to \(A(F)\oplus A(G)\), and that a closed \(F'\) isomorphic
        to \(F\) gives \(E\cong F'\times G\), although \(F'\) need not be a complement of \(G\).</p>

        <p><b>\(E/F\cong G\) for a split subspace.</b> The book leaves this verification to the reader. I
        showed that the canonical projection, restricted to \(G\), is a bijection \(G\to E/F\) that is
        continuous and open, using the quotient topology and the product topology of \(E=F\times G\).</p>

        <p><b>The proofs on p. 62.</b> Why the graph of a continuous linear map is closed, and why the test
        &ldquo;\(e_n\to0\) and \(Ae_n\to e'\) imply \(e'=0\)&rdquo; gives a closed graph (2.2.17); why \(F\)
        and \(\ker P\) are closed and \(E=F\oplus\ker P\) (2.2.18); the whole proof of the fundamental
        isomorphism theorem 2.2.19, including \(\|M\|\le\|A\|\); and how a split exact sequence
        \(0\to G\to E\to F\to0\) gives \(E/G\cong F\) and \(E\cong G\oplus F\), which the book states without
        proof.</p>

        <p><b>Around these.</b> The details of the quotient norm on p. 47 (that \(\pi(D_r(0))\) is the open
        disk \(D_r([0])\), the quotient topology, why \(\pi\) is open, and that the closed ball of \(E/F\) is
        the closure of \(\pi(B_r(0))\)), every step of the open mapping theorem on p. 61, and the continuity
        of the operations of a normed space and of the inner product on p. 41.</p>""",
        used=r"Banach's isomorphism theorem, the open mapping theorem and the Baire category theorem, quotient norms and the quotient topology, product norms, the closed graph theorem, the fundamental isomorphism theorem.",
        notes_pages=10, notes_desc=NOTES_STD,
        ann_pages=4, ann_desc="Pages 41, 47, 61 and 62 of Abraham&ndash;Marsden&ndash;Ratiu with my notes.",
    ),
    dict(
        anchor="isometries-real-and-complex",  # link: left-to-the-reader.html#isometries-real-and-complex
        slug="isometries-real-complex", status="complete", corrects=True,
        title="Isometries, Real and Complex",
        short="Isometries, real and complex",
        field="Linear algebra (Euclidean and unitary spaces)",
        src=LAX + ", Ch. 7, Thm. 12 and Exercises 4 and 11 &middot; 2021",
        overview=r"""
        <p>Chapter 7 of Lax studies the mappings of a Euclidean space that preserve distances. Theorem 12
        says that an isometry \(M\) with \(M(0)=0\) is linear and satisfies \(M^*M=I\), that it is invertible
        with an isometric inverse, and that \(\det M=\pm1\). For a complex Euclidean space the book defines a
        unitary map to be a linear isometry. I completed the proof of linearity in the real case, found which
        reflections are self-adjoint, and worked out why the complex case needs linearity as an
        assumption.</p>

        <p class="fix"><b>Corrections to the book.</b> The proof of Theorem 12(i) shows only that
        \(M(x+y)=M(x)+M(y)\) and then says that this proves part (i), but additivity alone is not linearity;
        the missing step is below. Exercise 4 asks to show \(R^*=R\) for the reflection \(R\) across any plane
        in \(\mathbb{R}^3\). A reflection across a plane that does not pass through the origin is not linear,
        so it has no adjoint: \(R^*=R\) holds only for planes through the origin, while \(R^2=I\) holds for
        every plane.</p>

        <p><b>Homogeneity, the step missing from Theorem 12(i).</b> I proved \(M(cx)=cM(x)\) for real \(c\).
        Since \(M\) preserves the scalar product, \((Mx,M(cx))=(x,cx)=c\|x\|^2\), and this is also
        \(\|x\|\,\|cx\|\cos\theta\), where \(\theta\) is the angle between \(Mx\) and \(M(cx)\). So
        \(\cos\theta=\pm1\) according to the sign of \(c\), \(M(cx)\) is parallel to \(cMx\), and since
        \(\|M(cx)\|=|c|\,\|Mx\|\), \(M(cx)=cM(x)\).</p>

        <p><b>Why a complex isometry need not be linear.</b> In a complex Euclidean space an isometry that
        maps 0 to 0 preserves only the real part of the scalar product, \(\operatorname{Re}(Mx,My)=
        \operatorname{Re}(x,y)\). That still gives additivity, but if \(M(cx)=c'Mx\), the conditions give only
        \(|c'|=|c|\) and \(\operatorname{Re}\bar c'=\operatorname{Re}\bar c\), so \(c'\) can be \(c\) or
        \(\bar c\): \(M(cx)\) can turn \(Mx\) the opposite way to the one in which \(c\) would turn it. So
        linearity has to be assumed. I also solved Exercise 11: testing
        \(\operatorname{Re}(x,M^*My)=\operatorname{Re}(x,y)\) with \(x=e_i\) and \(x=ie_i\) gives the real and
        imaginary parts of \((M^*My)_i\), so \(M^*M=I\); and conversely \(M^*M=I\) makes \(M\) unitary.</p>

        <p><b>Around these.</b> Why every isometry is a translation composed with an isometry that maps 0 to
        0; why, for an isometry, \(M(0)=0\) if and only if \(\|Mx\|=\|x\|\); the converse that a map
        preserving the scalar product is an isometry; that \(M^*\) can be used only after \(M\) is known to be
        linear; why \(M\) is invertible; and a proof that \(M^{-1}\) is an isometry, which the book calls
        obvious.</p>""",
        used=r"the scalar product recovered from the norm, the equality case of the Cauchy&ndash;Schwarz inequality, adjoints, invertibility of one-to-one linear maps in finite dimensions, the real and imaginary parts of a complex scalar product.",
        notes_pages=5, notes_desc=NOTES_STD,
        ann_pages=5, ann_desc="Pages 87&ndash;89 and 95&ndash;96 of Lax with my notes, in which &ldquo;iso&rdquo; means isometry.",
    ),
    dict(
        anchor="second-derivative-test-and-law-of-inertia",  # link: left-to-the-reader.html#second-derivative-test-and-law-of-inertia
        slug="second-derivative-test-law-of-inertia", status="complete", corrects=True,
        title="The Second-Derivative Test and the Law of Inertia",
        short="The second-derivative test and the law of inertia",
        field="Quadratic forms and multivariable calculus",
        src=LAX + ", Ch. 8, &sect;1, Thm. 1 and Lemma 2 &middot; 2021",
        overview=r"""
        <p>Chapter 8 of Lax opens with the Hessian of a function at a critical point, the diagonalization of a
        quadratic form by completing squares (Theorem 1), and the law of inertia (Theorem 1(b), through
        Lemma 2). The book stops at saying that near a critical point the behaviour of \(f\) is governed by the
        quadratic term. I worked out from the eigenvalues of the Hessian when a critical point is a minimum, a
        maximum or a saddle point, and when the quadratic term cannot decide, and I went through the proofs of
        Theorem 1 and Lemma 2 line by line.</p>

        <p class="fix"><b>Corrections to the book.</b> On p. 103 the completed square leaves out a term. When
        the terms containing \(y_1\) are grouped, the sum \(\sum_{i,j\ge2}h_{ij}y_iy_j\) remains, and the
        book's display drops it. With it the display reads
        $$\begin{aligned}q(y)={}&h_{11}\Big(y_1+h_{11}^{-1}\sum_{j\ge2}h_{1j}y_j\Big)^2\\&-h_{11}^{-1}\Big(\sum_{j\ge2}h_{1j}y_j\Big)^2\\&+\sum_{i,j\ge2}h_{ij}y_iy_j.\end{aligned}$$
        On p. 104 the book prints \(p_1\) where \(p_+\) is meant.</p>

        <p><b>The second-derivative test from the eigenvalues.</b> At a critical point
        \(f(a+y)=f(a)+\tfrac12q(y)+\|y\|^2\epsilon(\|y\|)\) with \(q(y)=(y,Hy)\). If \(H\) is definite,
        \(|q(y)|\ge(\text{smallest }|\text{eigenvalue}|)\,\|y\|^2\), so for small \(y\) the remainder cannot
        change the sign: all eigenvalues positive gives a minimum, all negative a maximum (and then
        \(\det H\), a product of \(n\) negative numbers, is positive when \(n\) is even). If the eigenvalues
        are nonzero but of both signs, \(q\) is positive along some eigenvectors and negative along others, so
        \(a\) is a saddle point. If an eigenvalue is 0 and the others have one sign, \(q=0\) along its
        eigenvector, the remainder decides, and \(q\) alone cannot. For two variables I derived the usual
        test from \(\det H=a_1a_2=f_{xx}f_{yy}-f_{xy}^2\) and \(a_1+a_2=f_{xx}+f_{yy}\).</p>

        <p><b>When all diagonal terms vanish.</b> If every \(h_{ii}=0\) but \(h_{12}\ne0\), the book takes
        \(y_1+y_2\) and \(y_1-y_2\) as new variables. I computed it: with \(y_1'=y_1+y_2\) and
        \(y_2'=y_1-y_2\), the two cross terms become \(\tfrac{h_{12}}{2}\big(y_1'^2-y_2'^2\big)\), so
        \(h_{11}'=h_{12}/2\ne0\) and the completing of squares can go on. I also showed why the change of
        variables \(z=Ly\) is invertible: \(L\) is triangular with 1's on the diagonal.</p>

        <p><b>Around these.</b> The converse of Exercise 1 (in a complex space, if \((x,Mx)\) is real for all
        \(x\), then \(M=M^*\)); why the Hessian is symmetric; the dimension count in Lemma 2, with the map that keeps the
        \(z\)-components with \(d_i>0\); that the \(d_i\) are the eigenvalues of \(H\) only for an orthogonal
        change of variables, while the numbers of positive, negative and zero \(d_i\) are the same in every
        diagonalization; and that all of this holds for a complex \(H=H^*\), with \(|z_i|^2\) in place of
        \(z_i^2\).</p>""",
        used=r"Taylor's formula to second order, equality of mixed partials, the spectral theorem for real symmetric matrices, eigenvalue bounds for a quadratic form, completing squares and triangular changes of variables.",
        notes_pages=5, notes_desc="Yellow boxes are my notes, green boxes my main work, and the orange box an unfinished attempt at Exercise 3.",
        ann_pages=5, ann_desc="Pages 101&ndash;105 of Lax with my notes. The red box on p. 103 is my addition to the book's formula, and the &ldquo;+&rdquo; over p<sub>1</sub> on p. 104 is my correction.",
    ),
    dict(
        anchor="eigenvalue-perturbation-and-avoided-crossing",  # link: left-to-the-reader.html#eigenvalue-perturbation-and-avoided-crossing
        slug="eigenvalue-perturbation-avoided-crossing", status="complete", corrects=True,
        title="Eigenvalue Perturbation and Avoided Crossing",
        short="Eigenvalue perturbation and avoided crossing",
        field="Matrix analysis and perturbation theory",
        src=LAX + ", Ch. 9, &sect;&sect;2&ndash;5, Thms. 6&ndash;12 &middot; 2021",
        overview=r"""
        <p>Sections 2&ndash;5 of Chapter 9 of Lax study how the eigenvalues and eigenvectors of a matrix
        \(A(t)\) depend on \(t\). Eigenvalues move continuously (Theorem 6); a simple eigenvalue and its
        eigenvector move differentiably (Theorems 7 and 8, with Lemmas 9 and 10 and Theorem 11); a multiple
        eigenvalue of a self-adjoint \(A(t)\) splits under a condition on \(P\dot A(0)P\) (Theorem 12); and a
        one-parameter family of real symmetric matrices in general avoids double eigenvalues, the avoided
        crossing found in quantum mechanics. I worked out the derivative count behind Lemma 10, what the
        derivation before Theorem 12 does and does not prove, and the reasoning behind the parameter count for
        avoided crossing, together with the smaller steps the book leaves out.</p>

        <p class="fix"><b>Corrections to the book.</b> Two misprints: on p. 131 the \(i\)th principal minor is
        written \(A_{ji}\), which should be \(A_{ii}\); and on p. 135 the book appeals to Theorem 2&prime; of
        Chapter 3, but the result it uses is Theorem 5&prime; of Chapter 3 (p. 27).</p>

        <p><b>The \(k\)th derivative of a determinant, and Lemma 10.</b> For Lemma 9 the book differentiates
        \(p(s)=\det(sI-A)\) once; for Lemma 10 it only says that differentiating \(k\) times gives a sum of
        determinants of principal minors. I counted the terms: in the \(k\)th derivative each determinant with
        \(k\) differentiated columns occurs \(\binom21\binom32\cdots\binom{k}{k-1}=k!\) times, so
        \(p^{(k)}(0)\) is \((-1)^{n-k}\,k!\) times the sum of the determinants of the \((n-k)\times(n-k)\)
        principal minors of \(A\). I also wrote the last step of Lemma 10 as a linear map: the map that keeps the first \(k\) components
        of the vectors of the nullspace \(N\) has a nonzero kernel if \(\dim N>k\), which is impossible, so
        \(\dim N\le k\).</p>

        <p><b>What Theorem 12 assumes and what it proves.</b> Before Theorem 12 the book presumes that
        differentiable \(a(t)\) and \(h(t)\) exist, and finds that \(\dot a(0)\) must be an eigenvalue of
        \(P\dot A(0)P\) on \(N\). I noted that this holds for every branch \(a(t)\to a_0\), that different
        branches can have different \(\dot a(0)\), and that it does not prove that such branches exist;
        Theorem 12 does. In its proof exactly \(k\) roots \(a_j(t)\) tend to \(a_0\), but their distinctness is
        not yet known. It follows from \(\dot a_j(0)=d_j\): the \(d_j\) are distinct, so the \(a_j(t)\) are
        distinct and simple for small \(t\ne0\), and Theorem 8 makes each \(h_j(t)\) continuous there. I
        derived (38) from (37) and (37)&prime;: not every \(|x_i(t)|\) can tend to 0, so for a \(j\) with
        \(|x_j(t)|\not\to0\) the factor \(|d_j-(a(t)-a(0))/t|\) must tend to 0; and since the \(d_i\) are
        distinct, \((a(t)-a(0))/t\) cannot approach two of them, so \(|x_i(t)|\to0\) for \(i\ne j\).</p>

        <p><b>Avoided crossing.</b> I went through the parameter count. A unit vector in \(\mathbb{R}^n\)
        depends on \(n-1\) parameters, because its \(n\) components satisfy one relation; and for a double
        eigenvalue it is the eigenspace that counts, not the eigenvectors, because the eigenvalues and
        eigenspaces determine the matrix, \(A=\sum a_jP_j\). The real symmetric matrices form a space of
        dimension \(N=n(n+1)/2\), and \(A(t)\) is a curve in it. A crossing means that the curve meets the
        \((N-2)\)-dimensional set of degenerate matrices, which a curve in general misses; and the matrices
        with \(k\) double eigenvalues form a set of dimension \(N-2k\).</p>

        <p><b>Around these.</b> Why the coefficients of \(\det(sI-A)\) depend continuously on \(A\); reading
        &ldquo;differentiable&rdquo; in Theorems 7 and 8 as \(C^1\), as the implicit function theorem needs;
        why the \(i\)th component of \(h\) is nonzero in Lemma 9; the roots of unity behind the factorization
        in Theorem 11; what \((l,h)\ne0\) says about the eigenvectors of \(A\) and \(A^T\); why no choice of
        eigenvector is continuous in the book's \(2\times2\) example; why \(PA=aP\), and what
        \(P\dot A(0)P\) is in a basis adapted to \(N\); and the steps of Lemma 13.</p>""",
        used=r"the implicit function theorem, multilinearity of the determinant and principal minors, the range of a matrix as the annihilator of the nullspace of its transpose, generalized eigenvectors, orthogonal projections and the spectral resolution of self-adjoint matrices, compactness of the unit sphere in \(\mathbb{C}^n\), roots of unity, dimension counts for spaces of symmetric matrices.",
        notes_pages=7, notes_desc=NOTES_STD,
        ann_pages=15, ann_desc="Pages 126 and 129&ndash;142 of Lax with my notes; the misprints on pp. 131 and 135 are corrected in place.",
    ),
    dict(
        anchor="rayleigh-quotient-min-max-and-interlacing",  # link: left-to-the-reader.html#rayleigh-quotient-min-max-and-interlacing
        slug="rayleigh-quotient-min-max-interlacing", status="complete", corrects=True,
        title="The Rayleigh Quotient, the Min-Max Principle and Interlacing",
        short="The Rayleigh quotient, the min-max principle and interlacing",
        field="Spectral theory and matrix inequalities",
        src=LAX + ", Ch. 8, Thm. 10, and Ch. 10, Thms. 14&ndash;19 &middot; 2021",
        overview=r"""
        <p>In Chapter 8 of Lax the eigenvalues of a self-adjoint map are found as minima and maxima of the
        Rayleigh quotient \(R(x)=(x,Hx)/(x,x)\) and characterized by Fischer's min-max principle
        (Theorem 10). Chapter 10 uses the min-max principle for eigenvalue inequalities: eigenvalues on a
        subspace (Theorem 14), interlacing (Theorem 15), monotonicity (Theorem 16), the bound
        \(|n_j-m_j|\le\|M-N\|\) (Theorem 17), the Wielandt&ndash;Hoffman inequality (Theorem 18) and the
        concavity of the smallest eigenvalue (Theorem 19). I proved the steps that the book calls clear or
        leaves to the reader.</p>

        <p class="fix"><b>Corrections to the book.</b> Two misprints in the Rayleigh quotient: in (37) the
        minimum is taken over \(x\ne0\), not \(s\ne0\) (p. 113); and in (37)&prime; the largest eigenvalue is
        \(a_n=\max_{x\ne0}(x,Hx)/(x,x)\), not a minimum (p. 114).</p>

        <p><b>The min-max principle, and the proofs of (42) and (44).</b> For every subspace \(S\) of
        dimension \(j\), \(\max_S R\ge a_j\), and for one such \(S\), \(R\le a_j\) on all of it, so the two
        become equal. The book says that (42) follows from (36); I proved it. For \(x=\sum_{i\ge j}c_if_i\),
        with the \(f_i\) orthonormal eigenvectors, \(R(x)=\sum|c_i|^2a_i\big/\sum|c_i|^2\); if this were less
        than \(a_j\), then \(\sum|c_i|^2a_i\lt \sum|c_i|^2a_j\), which is impossible because \(a_j\le a_i\) term
        by term. The same argument with \(i\le j\) gives (44).</p>

        <p><b>Interlacing, Theorem 15.</b> The book proves it in a few lines and says that \(b_i\le a_{i+1}\)
        follows &ldquo;analogously&rdquo;. I wrote out both contradictions by counting the eigenvalues below
        \(c\), with Theorem 14 applied to \(A-c\) and \(B-c\). If \(a_j>b_j\) and \(b_j\lt c\lt a_j\), at most
        \(j-1\) of the \(a_i\) but at least \(j\) of the \(b_i\) are below \(c\), which contradicts
        \(p_-(B-c)\le p_-(A-c)\); so \(a_i\le b_i\). If \(b_j>a_{j+1}\) and \(a_{j+1}\lt c\lt b_j\), at least
        \(j+1\) of the \(a_i\) but at most \(j-1\) of the \(b_i\) are below \(c\), a difference of 2, while
        Theorem 14 allows at most 1; so \(b_i\le a_{i+1}\).</p>

        <p><b>Monotonicity through the degenerate points, Theorem 16.</b> In the second proof the eigenvalue
        \(a(t)\) of \(A(t)=M+t(N-M)\) increases wherever the eigenvalues are distinct, and the book says that
        with finitely many degenerate \(t\) this &ldquo;is enough&rdquo;. I proved that it is. Between two
        degenerate points \(t_1\lt t_2\), fix \(x_1\lt x_2\) in \((t_1,t_2)\) and let
        \(\epsilon=a(x_2)-a(x_1)>0\). Continuity of \(a\) at \(t_1\) and \(t_2\) gives \(x_1'\in(t_1,x_1)\) and
        \(x_2'\in(x_2,t_2)\) with \(|a(t_i)-a(x_i')|\lt \epsilon/3\), and since \(a(x_2')-a(x_1')\ge\epsilon\),
        \(a(t_2)-a(t_1)>\epsilon-2\epsilon/3>0\).</p>

        <p><b>Around these.</b> Why the Rayleigh quotient is continuous away from 0 and has a minimum and a
        maximum on the unit sphere; replacing \(g\) by \(ig\); why the minimum and the maximum of \(R\) are
        \(a_1\) and \(a_n\); why \(|R_H(g)-a|=O(\epsilon^2)\), from the Taylor expansion at an eigenvector;
        the generalized Rayleigh quotient as an ordinary one for \(M^{-1}H\) with the scalar product
        \((x,My)\); the dimension count in Theorem 14; Theorem 17 from (44)&prime;; the compactness, the
        continuity of \(\operatorname{tr}(NM)\) and the simultaneous diagonalization in the
        Wielandt&ndash;Hoffman proof; and Theorem 19 for any combination with nonnegative coefficients.</p>""",
        used=r"compactness of the unit sphere and the extreme value theorem, differentiability of the Rayleigh quotient, Taylor expansion at a critical point, the counts \(p_\pm\) of positive and negative eigenvalues, the derivative of a simple eigenvalue (Ch. 9), simultaneous diagonalization of commuting self-adjoint matrices, the trace form of the Hilbert&ndash;Schmidt norm.",
        notes_pages=6, notes_desc=NOTES_STD,
        ann_pages=13, ann_desc="Pages 113&ndash;118 and 160&ndash;166 of Lax with my notes. On p. 116 the P<sub>i</sub> are the coefficients of x in the eigenvectors f<sub>i</sub>, not projections.",
    ),
]

STATUS = {"complete": ("complete", "Complete"), "attempt": ("partial", "Attempt")}


def _size(path):
    full = OUT / path
    if not full.exists():
        return ""
    n = full.stat().st_size
    return f"{n / 1048576:.1f} MB" if n >= 1048576 else f"{round(n / 1024, -1):.0f} KB"


def _card(e, kind):
    slug, rid = e["slug"], "reader-" + e["slug"]
    pdf, jpg = f"pdfs/{slug}-{kind}.pdf", f"pdfs/{slug}-{kind}.jpg"
    if kind == "notes":
        label, pages, desc = "Notes", e["notes_pages"], e["notes_desc"]
        meta = f"Typeset write-up &middot; {pages} pages &middot; {_size(pdf)}"
        rtitle, alt = f"{e['short']}: notes", "First page of the typeset notes"
    else:
        label, pages, desc = "Annotated pages", e["ann_pages"], e["ann_desc"]
        meta = f"Book pages with my notes &middot; {pages} pages &middot; {_size(pdf)}"
        rtitle, alt = f"{e['short']}: annotated pages", "Part of the first annotated page"
    rtitle = rtitle.replace('"', "&quot;")
    dl = f"{slug}-{kind}.pdf"
    attrs = f'data-pdf="{pdf}" data-title="{rtitle}" data-reader="{rid}" data-download="{dl}"'
    return f"""          <figure class="doc">
            <button class="thumb" type="button" {attrs} aria-label="Read {label.lower()} here">
              <img src="{jpg}" alt="{alt}" loading="lazy">
            </button>
            <figcaption>
              <div class="doc-title">{label}</div>
              <div class="doc-meta">{meta}</div>
              <p>{desc}</p>
              <div class="actions">
                <button type="button" class="btn primary" aria-expanded="false" {attrs}>Read here</button>
                <a class="btn" href="{pdf}" target="_blank" rel="noopener">New tab</a>
                <a class="btn" href="{pdf}" download="{dl}">Download</a>
              </div>
            </figcaption>
          </figure>"""


def _ext_links(e):
    """Optional outside links for an entry, e.g. links=[("My answer on Mathematics Stack Exchange", url)]."""
    if not e.get("links"):
        return ""
    items = "\n".join(f'          <a class="btn" href="{url}" target="_blank" rel="noopener">{label} &#8599;</a>'
                      for label, url in e["links"])
    return f"""

        <p class="ext-links">
{items}
        </p>"""


def _used(e):
    """Optional line naming the mathematics used, e.g. used="Lindel&ouml;f's lemma, compactness, ..."."""
    if not e.get("used"):
        return ""
    return f"""

        <p class="used"><b>Mathematics I used:</b> {e['used']}</p>"""


def _entry(e, page_file="left-to-the-reader.html"):
    chip_class, chip_label = STATUS[e["status"]]
    fix = '<span class="chip fix">Corrects the book</span>' if e.get("corrects") else ""
    link = f"{SITE_URL}/{page_file}#{e['anchor']}"
    return f"""
    <details class="note" id="{e['anchor']}">
      <summary>
        <span class="t">{e['title']}</span>
        <span class="chips"><span class="chip {chip_class}">{chip_label}</span>{fix}</span>
        <span class="src">{e['src']}</span>
        <span class="field">Field: {e['field']}</span>
      </summary>
      <div class="body">
        <div class="permalink">
          <span class="permalink-label">Link to this entry</span>
          <a href="#{e['anchor']}">{link.split("://", 1)[1]}</a>
          <button type="button" class="copy-link" data-copy="{link}">Copy link</button>
        </div>{e['overview']}{_used(e)}{_ext_links(e)}

        <div class="docs">
{_card(e, "notes")}

{_card(e, "annotated")}
        </div>

        <div class="reader" id="reader-{e['slug']}" hidden></div>
      </div>
    </details>"""


READER = r"""    <h1>Left to the Reader (Math)</h1>
    <p class="lede">Proofs from the books I have studied, completed by me.</p>

    <p>Books often leave out steps of a proof, give only a sketch, or leave a proof as an exercise. They
    also contain mistakes: misprints, a dropped sign or term, a wrong cross-reference, a missing hypothesis,
    and occasionally a step that does not work as written. Here I have collected a few such proofs that I
    have completed, together with my corrections. Most are complete; some are attempts, and in those the notes state where the
    argument fails. Each entry has a short overview, my typeset notes, and the book
    pages with my annotations.</p>

    <div class="legend-row">
      <div class="legend">
        <span><span class="chip complete">Complete</span> completed proof</span>
        <span><span class="chip partial">Attempt</span> attempted proof</span>
        <span><span class="chip fix">Corrects the book</span> fixes a mistake in the book</span>
      </div>
      <button type="button" class="btn toggle-all" data-toggle-all>Expand all</button>
    </div>
""" + "\n".join(_entry(e) for e in ENTRIES) + r"""

    <!-- To add an entry, add a dict to ENTRIES in build.py (and the PDFs and covers to pdfs/), then run
         python3 build.py .   -->"""

# ---- Left to the Reader (Physics) ---------------------------------------------
WEINBERG = "Weinberg, <i>The Quantum Theory of Fields</i>, Vol. 1"

PHYSICS_ENTRIES = [
    dict(
        anchor="weinberg-symmetries-and-stones-theorem",  # link: left-to-the-reader-physics.html#weinberg-symmetries-and-stones-theorem
        slug="weinberg-symmetries-stone", status="complete",
        title="From Weinberg&rsquo;s Symmetries to Stone&rsquo;s Theorem",
        short="Weinberg's symmetries and Stone's theorem",
        field="Quantum field theory and functional analysis",
        src=WEINBERG + ", &sect;&sect;2.2&ndash;2.4 &middot; " + AMR + ", &sect;5.3 and Supplements 8.4A&ndash;8.4B &middot; 2025",
        overview=r"""
        <p>In Sections 2.2&ndash;2.4 of <i>The Quantum Theory of Fields</i>, Weinberg lets a symmetry act on
        the Hilbert space of states by a unitary operator \(U(T(\theta))\), which near the identity he writes
        as a power series \(1+i\theta^at_a+\cdots\) with Hermitian generators \(t_a\); for the
        Poincar&eacute; group these are \(J^{\rho\sigma}\) and \(P^\rho\). He states these things the way a
        physicist does. To understand them as mathematics, I read alongside them Section 5.3 of Abraham,
        Marsden and Ratiu (the Lorentz group, and the unitary group of a Hilbert space with Stone's and
        Nelson's theorems) and their Supplements 8.4A&ndash;8.4B on unbounded operators and Stone's
        theorem. The notes match each piece of Weinberg with a piece of this mathematics.</p>

        <p><b>From generators to Stone's theorem.</b> A unitary representation is an action of the group by
        unitary maps, so each one-parameter subgroup \(t\mapsto\rho(\exp t\xi)\) is a continuous
        one-parameter unitary group. By Stone's theorem it is \(e^{tA}\) with \(A=iA'\) skew-adjoint, and
        \(A'\) is Weinberg's Hermitian generator. In infinite dimensions such generators are usually
        unbounded, which is why closed operators, adjoints, and the difference between symmetric and
        self-adjoint come first.</p>

        <p><b>The Lorentz group.</b> From the Minkowski metric I derived \(L^TSL=S\), wrote the Lorentz group
        as the level set of the submersion \(\psi(P)=P^TSP\), found its dimension \(16-10=6\) and its Lie
        algebra \(SA+A^TS=0\), showed that conjugation preserves the Lie algebra, and found the block form of
        its elements: three rotations and three boosts. This is Weinberg's antisymmetry
        \(\omega_{\mu\nu}=-\omega_{\nu\mu}\), and the reason there are six \(J^{\rho\sigma}=-J^{\sigma\rho}\).</p>

        <p><b>The power series, and the operator theory.</b> With Nelson's theorem and Varadarajan's product
        of exponentials \(\exp(t_1X_1)\cdots\exp(t_mX_m)\), I showed that on Nelson's dense subspace
        \(U(T(\theta))\psi\) is \(C^\infty\) in the parameters, so it has a Taylor expansion to any order;
        the full series converges for analytic vectors, and for abelian groups
        \(U(T(\theta))=\exp(it_a\theta^a)\) holds for all \(\theta\). I also proved the facts about unbounded
        operators that the book calls easy to see (the closability criterion, the uniqueness of the adjoint,
        that self-adjoint operators are closed, that symmetric operators are closable with symmetric
        closure), a step of Proposition 8.4.12, and that \(\tfrac{d}{dt}U_tx=iAU_tx\) at every time, not
        only at \(t=0\).</p>""",
        used=r"unitary representations of Lie groups, Stone's theorem, Nelson's theorem and analytic vectors, unbounded, closed, symmetric and self-adjoint operators, the Lorentz group as a level set of a submersion, Lie algebras of matrix groups, products of exponentials (Varadarajan).",
        notes_pages=11, notes_desc="Yellow boxes are my notes and green boxes my main work; orange boxes show what does not work.",
        ann_pages=15, ann_desc="Pages 53&ndash;55 and 58&ndash;59 of Weinberg, and pages 337&ndash;338, 495&ndash;500 and 502&ndash;503 of Abraham&ndash;Marsden&ndash;Ratiu, with my notes.",
    ),
]

PHYSICS = r"""    <h1>Left to the Reader (Physics)</h1>
    <p class="lede">Physics from the books I have studied, connected with mathematical rigour.</p>

    <p>Here I have collected notes in which I connect the physics in the books I have studied with
    mathematical rigour, and explain the physics in depth. Each entry has a short overview, my typeset
    notes, and the book pages with my annotations.</p>

    <div class="legend-row">
      <div class="legend">
        <span><span class="chip complete">Complete</span> completed work</span>
        <span><span class="chip partial">Attempt</span> attempted work</span>
      </div>
      <button type="button" class="btn toggle-all" data-toggle-all>Expand all</button>
    </div>
""" + "\n".join(_entry(e, "left-to-the-reader-physics.html") for e in PHYSICS_ENTRIES) + r"""

    <!-- To add an entry, add a dict to PHYSICS_ENTRIES in build.py (and the PDFs and covers to pdfs/), then
         run python3 build.py .   -->"""

# ---- Old Problems -------------------------------------------------------------
PROBLEMS = r"""    <h1>Old Problems</h1>

    <div class="empty">Problems will be added here.</div>

    <!-- Template for a new problem (remove the "empty" line above once there is one):
    <details class="note" id="short-name-of-the-problem">
      <summary>
        <span class="t">Title of the problem</span>
        <span class="src">Source, if any</span>
      </summary>
      <div class="body">
        <p class="stmt">Statement, with inline maths \( ... \) and display maths $$ ... $$.</p>
        <p><b>Solution.</b> ...</p>
      </div>
    </details>
    -->"""

# ---- Old Notes ----------------------------------------------------------------
def _old_note(slug, title, meta, desc, pages, alt):
    pdf, jpg, rid = f"pdfs/{slug}.pdf", f"pdfs/{slug}.jpg", f"reader-{slug}"
    attrs = (f'data-pdf="{pdf}" data-title="{title}" data-reader="{rid}" '
             f'data-download="{slug}.pdf"')
    return f"""    <div class="docs single">
      <figure class="doc wide">
        <button class="thumb" type="button" {attrs} aria-label="Read {title} here">
          <img src="{jpg}" alt="{alt}" loading="lazy">
        </button>
        <figcaption>
          <div class="doc-title">{title}</div>
          <div class="doc-meta">{meta} &middot; {pages} pages &middot; {_size(pdf)}</div>
          <p>{desc}</p>
          <div class="actions">
            <button type="button" class="btn primary" aria-expanded="false" {attrs}>Read here</button>
            <a class="btn" href="{pdf}" target="_blank" rel="noopener">New tab</a>
            <a class="btn" href="{pdf}" download="{slug}.pdf">Download</a>
          </div>
        </figcaption>
      </figure>
    </div>
    <div class="reader" id="{rid}" hidden></div>"""


OLD_NOTES = """    <h1>Old Notes</h1>
    <p class="lede">Older notes only.</p>

""" + _old_note(
    "olympiad-notes-number-theory-combinatorics",
    "Number Theory and Combinatorics",
    "Handwritten olympiad notes",
    "Notes I wrote for mathematical olympiads during school and college, in English and Bangla: gcd and "
    "lcm, congruences and modular inverses, cycles of powers modulo <i>m</i>, Euler&rsquo;s and Fermat&rsquo;s "
    "theorems, the totient function and inclusion&ndash;exclusion, last digits and card shuffling.",
    60, "The page on modular arithmetic") + """

    <!-- To add another set of notes, put <slug>.pdf and a cover <slug>.jpg in pdfs/ and add
         another _old_note(...) block above in build.py. -->"""

# ---- YouTube Videos ---------------------------------------------------------------
# One dict per video, newest first. To give a video its notes, put <slug>.pdf and a cover <slug>.jpg
# (an image of the first page) in pdfs/, and add to that video's notes list:
#     dict(slug="<slug>", title="OneNote notes", pages=<number of pages>, desc="One line on what they contain"),
# then rebuild. A video whose notes list is empty shows a short placeholder in its "My notes" menu.
CHANNEL_URL = "https://www.youtube.com/@rafidbinazad5321"

VIDEOS = [
    dict(
        id="cst3seuOTI8", anchor="spectral-factorization-theorem",
        title="Spectral Factorization Theorem",
        topic="Digital signal processing", date="January 2025", length="39:51",
        description=r"""<p>Following Hayes's <i>Statistical Digital Signal Processing and Modeling</i> (&sect;3.5), I
          prove the spectral factorization theorem: if \(\ln P_y(z)\) is analytic in an annulus \(r\lt |z|\lt 1/r\)
          containing the unit circle, then
          $$P_y(z)=\sigma_0^2\,Q(z)\,Q^*(1/z^*)$$
          with \(Q\) a causal, stable, minimum-phase filter. So the process can be produced by passing white
          noise of variance \(\sigma_0^2\) through \(Q\), and turned back into white noise by the stable inverse
          filter \(1/Q\), even for a spectrum like \(\sin(\ln z)+2\), where no factorization can be seen by
          eye.</p>
          <p><b>How it is proved.</b> The tools are analyticity, power series and Laurent series. On the unit
          circle the Laurent series of \(\ln P_y(z)\) is the Fourier series of the real function
          \(\ln P_y(e^{j\omega})\), so its coefficients satisfy \(c^*(k)=c(-k)\). Splitting the series into
          its negative and positive powers and exponentiating gives \(\sigma_0^2=e^{c(0)}\), \(Q(z)\) and
          \(Q^*(1/z^*)\). Since \(\ln Q\) is analytic outside the disc of radius \(r\), \(Q\) has neither poles
          nor zeros there: it is stable and minimum phase, with a stable inverse. Causality comes from the
          power series of \(Q^*(1/z^*)\) about \(0\): the substitution \(p=1/z^*\) turns it into
          \(Q(z)=\sum_{k\ge0}q(k)z^{-k}\), the z-transform of a unique causal sequence.</p>
          <p><b>Along the way.</b> I show that a stable LTI filter keeps a zero-mean WSS input WSS with finite
          variance, derive \(P_y(z)=P_x(z)H(z)H^*(1/z^*)\), and prove that a power spectrum is nonnegative: a
          narrow bandpass filter makes every average of \(P_x(e^{j\omega})\) over an interval nonnegative, a
          theorem of measure theory on averages then gives \(P_x\ge0\) almost everywhere, and continuity
          gives it everywhere.</p>""",
        notes=[
            dict(slug="video-spectral-factorization-notes", title="Spectral factorization", pages=11,
                 desc="The proof as I wrote it for the video, from the background on WSS processes to the proof that a power spectrum is nonnegative."),
        ],
    ),
    dict(
        id="XMIN2gyNuGM", anchor="kronig-penney-model",
        title="Kronig&ndash;Penney Model",
        topic="Solid-state physics", date="January 2023", length="27:37",
        description=r"""<p>The Kronig&ndash;Penney model of an electron in a periodic potential, here the Dirac comb
          \(V(q)=D\sum_n\delta(q-na)\), solved completely.</p>
          <p><b>Bloch's theorem from the symmetry.</b> Bloch's theorem is derived, not assumed. The Hamiltonian
          is invariant under the translation \(q\mapsto q+a\), and with the translation operator
          \(T(a)|q\rangle=|q+a\rangle\) I show that the probability density is periodic,
          \(|\varphi(q+a)|^2=|\varphi(q)|^2\). So \(\varphi(q+a)=e^{i\theta}\varphi(q)\), and iterating gives
          \(\varphi(q+na)=e^{iKna}\varphi(q)\), with the crystal wave number \(K\), which is not the
          \(k=\sqrt{2mE}/\hbar\) of the free motion between the deltas.</p>
          <p><b>Matching conditions and bands.</b> Integrating the Schr&ouml;dinger equation across each delta
          shows that \(\varphi\) is continuous there and that \(\varphi'\) jumps by
          \(\tfrac{2m}{\hbar^2}D\varphi(na)\). With Bloch's theorem only two coefficients remain, and these
          conditions give a homogeneous \(2\times2\) system whose determinant must vanish:
          $$\cos Ka=\cos ka+\frac{mD}{\hbar^2k}\sin ka.$$
          The left side lies in \([-1,1]\), so only some energies are allowed: plotting the right side shows the
          bands and the gaps, which begin at \(E_n=\hbar^2\pi^2n^2/(2ma^2)\). I plot \(E\) against \(K\) in the
          extended and the reduced zone (the first Brillouin zone), and compare it with the free-electron
          parabola.</p>
          <p><b>The boundary condition.</b> The relation above does not fix \(K\). For a lattice of \(N\) sites,
          large enough that its edges do not affect the wave function, the periodic boundary condition
          \(\varphi(q+Na)=\varphi(q)\) gives \(e^{iKNa}=1\), so \(K=2\pi\ell/(Na)\) for integers \(\ell\): \(N\) allowed states in each
          band.</p>""",
        notes=[
            dict(slug="video-kronig-penney-model", title="Kronig&ndash;Penney model", pages=9,
                 desc="The model, the matching conditions at the deltas, Bloch's theorem, the band condition and its plots, and the periodic boundary condition."),
            dict(slug="video-kronig-penney-invariance-periodicity", title="Invariance of the Hamiltonian and periodicity", pages=2,
                 desc="Why the invariance of the Hamiltonian under translations makes the probability density periodic."),
        ],
    ),
    dict(
        id="tvzfx-iXeYk", anchor="why-wave-functions-are-continuous",
        title="Why Wave Functions Are Continuous, and Solving the Schr&ouml;dinger Equation with Complete Rigour",
        topic="Quantum mechanics", date="January 2023", length="1:04:08",
        description=r"""<p>Why must a wave function be continuous, and when is its derivative continuous too? Textbooks
          impose these as rules; here I derive them from the Schr&ouml;dinger equation with real analysis, and
          then solve the standard problems rigorously.</p>
          <p><b>Uniqueness.</b> Writing \(\varphi''=\tfrac{2m}{\hbar^2}(V-E)\varphi\) as a system of two
          first-order equations, the contraction principle and Picard's theorem give a unique solution wherever
          the right side is Lipschitz, which holds where \(V\) is differentiable. The initial conditions are
          fixed indirectly, by how a wave function must behave.</p>
          <p><b>How a wave function must behave.</b> From \(\int|\varphi|^2=1\): I prove that if \(f\to L\ne0\)
          at infinity the integral diverges, and give a function with no limit at infinity whose integral still
          converges, so a wave function is taken to vanish at \(\pm\infty\). With Lebesgue's criterion for
          Riemann integrability (bounded, with a set of discontinuities of measure zero), an integrable
          \(|\varphi|^2\) means that \(\varphi\) is finite, with at most a null set of discontinuities. I also
          explain why the Dirac delta, integrable only as a distribution, cannot be a wave function.</p>
          <p><b>Continuity from the fundamental theorem of calculus.</b> Where \(V\) is bounded,
          \(\varphi''\) is Riemann integrable, so \(\varphi'=\int\varphi''\) is continuous and \(\varphi\) is
          differentiable, hence continuous; for a finite well, \(\varphi\) and \(\varphi'\) are continuous
          everywhere even though \(V\) jumps. I then solve the finite well, the infinite well as its limit
          \(V_0\to\infty\), and the delta well \(V=-V_0\delta(q)\). There, integrating across \(0\) shows that
          \(\varphi\) is still continuous while \(\varphi'\) jumps by \(-\tfrac{2m}{\hbar^2}V_0\varphi(0)\),
          which leaves a single bound state, with \(E=-mV_0^2/(2\hbar^2)\).</p>""",
        notes=[
            dict(slug="video-wave-function-continuity", title="Wave function&rsquo;s continuity", pages=15,
                 desc="Uniqueness, how a wave function must behave, why it is continuous, and the finite, infinite and delta wells."),
            dict(slug="video-wave-function-proof-of-the-theory", title="Proof of the theory", pages=2,
                 desc="Why a function with a nonzero limit at infinity cannot have a convergent integral, and a function with no limit whose integral converges."),
        ],
    ),
    dict(
        id="vugPm-wI9Iw", anchor="implicit-function-theorem",
        title="Intuition Behind the Implicit Function Theorem and Families of Curves",
        topic="Calculus", date="May 2022", length="20:39",
        description=r"""<p>An introduction to families of curves and the implicit function theorem, built on the
          derivative matrix.</p>
          <p><b>The theorem.</b> The level curves \(f(x,y)=c\) form a family of curves that do not intersect,
          and the question is when such a curve is, near a point, the graph of a function \(y=g(x)\). For
          \(f:U\subset\mathbb{R}^{n+m}\to\mathbb{R}^m\) of class \(C^r\) with \(f(x_0,y_0)=z_0\), the implicit
          function theorem gives a unique \(C^r\) function \(y=g(x)\) near \((x_0,y_0)\) with
          \(f(x,g(x))=z_0\), whenever the \(m\times m\) matrix \([\partial f_i/\partial y_j]\) is invertible at
          \((x_0,y_0)\). The uniqueness is only local: several branches can pass near the same point.</p>
          <p><b>Worked examples.</b> For \(f(x,y)=xy+x^2y^3=c\), I check that the partial derivatives exist and
          are continuous, so \(f\) is \(C^1\), and find where the theorem fails: \(\partial f/\partial
          y=x+3x^2y^2=0\), on the line \(x=0\) and along the curve \(y^2=-1/(3x)\). The plots show exactly this:
          the level curves turn back where they meet \(y^2=-1/(3x)\), so there \(y\) is not locally a function
          of \(x\). For a change of variables \(x=f_1(s,t)\), \(y=f_2(s,t)\), the theorem applied to
          \(F=(x-f_1,\,y-f_2)\) gives \(s\) and \(t\) as \(C^r\) functions of \(x\) and \(y\) wherever
          \(\frac{\partial f_1}{\partial s}\frac{\partial f_2}{\partial t}\ne\frac{\partial f_1}{\partial t}
          \frac{\partial f_2}{\partial s}\), and I compute the curve where this fails for a polynomial
          example.</p>
          <p><b>Optional sections.</b> The directional derivative and the derivative matrix \(T\), with
          \(Df=Tu\); why a corner is not differentiable (the forward and backward slopes differ); that
          continuous partial derivatives give differentiability; and that differentiability implies
          continuity.</p>""",
        notes=[
            dict(slug="video-ift-motivation", title="Motivation", pages=4,
                 desc="Families of curves, and where the first example, xy + x&sup2;y&sup3; = c, defines y as a function of x."),
            dict(slug="video-ift-implicit-function-theorem", title="Implicit function theorem", pages=4,
                 desc="The statement of the theorem and the uniqueness it gives."),
            dict(slug="video-ift-examples-to-explore", title="Examples to explore", pages=1,
                 desc="The two problems worked out in the video."),
            dict(slug="video-ift-plot", title="Plot", pages=2,
                 desc="The level curves of the first example, and where they turn back."),
            dict(slug="video-ift-po", title="PO", pages=4,
                 desc="The second example: s and t as functions of x and y."),
            dict(slug="video-ift-differentiability-and-continuity", title="Differentiability and continuity", pages=3,
                 desc="Directional derivatives, a corner that is not differentiable, and why differentiability implies continuity."),
            dict(slug="video-ift-derivative-matrix", title="Derivative matrix", pages=1,
                 desc="The derivative matrix T, with Df = Tu."),
        ],
    ),
]


def _video_note_card(v, n):
    pdf, jpg = f"pdfs/{n['slug']}.pdf", f"pdfs/{n['slug']}.jpg"
    rid = f"reader-video-{v['anchor']}"
    rtitle = f"{v['title']}: {n['title']}".replace('"', "&quot;")
    attrs = (f'data-pdf="{pdf}" data-title="{rtitle}" data-reader="{rid}" '
             f'data-download="{n["slug"]}.pdf"')
    return f"""            <figure class="doc">
              <button class="thumb" type="button" {attrs} aria-label="Read {n['title']} here">
                <img src="{jpg}" alt="First page of {n['title']}" loading="lazy">
              </button>
              <figcaption>
                <div class="doc-title">{n['title']}</div>
                <div class="doc-meta">{n['pages']} page{"" if n['pages'] == 1 else "s"} &middot; {_size(pdf)}</div>
                <p>{n['desc']}</p>
                <div class="actions">
                  <button type="button" class="btn primary" aria-expanded="false" {attrs}>Read here</button>
                  <a class="btn" href="{pdf}" target="_blank" rel="noopener">New tab</a>
                  <a class="btn" href="{pdf}" download="{n['slug']}.pdf">Download</a>
                </div>
              </figcaption>
            </figure>"""


def _video(v):
    url = f"https://www.youtube.com/watch?v={v['id']}"
    thumb = f"https://i.ytimg.com/vi/{v['id']}/hqdefault.jpg"
    if v["notes"]:
        notes_html = ("          <div class=\"docs\">\n"
                      + "\n".join(_video_note_card(v, n) for n in v["notes"])
                      + f"\n          </div>\n          <div class=\"reader\" id=\"reader-video-{v['anchor']}\" hidden></div>")
    else:
        notes_html = "          <p class=\"notes-empty\">The notes I wrote in OneNote for this video will be added here.</p>"
    return f"""
    <article class="video" id="{v['anchor']}">
      <div class="video-main">
        <a class="yt-thumb" href="{url}" target="_blank" rel="noopener" aria-label="Watch {v['title']} on YouTube">
          <img src="{thumb}" alt="" loading="lazy">
          <span class="yt-play" aria-hidden="true"></span>
          <span class="yt-len">{v['length']}</span>
        </a>
        <div class="video-head">
          <div class="video-title" role="heading" aria-level="2"><a href="{url}" target="_blank" rel="noopener">{v['title']}</a></div>
          <div class="video-meta">{v['topic']} &middot; {v['date']} &middot; {v['length']}</div>
          <a class="btn" href="{url}" target="_blank" rel="noopener">Watch on YouTube</a>
        </div>
        <div class="video-desc">
          {v['description']}
        </div>
      </div>
      <details class="video-notes">
        <summary>My notes for this video</summary>
        <div class="video-notes-body">
{notes_html}
        </div>
      </details>
    </article>"""


VIDEOS_PAGE = f"""    <h1>YouTube Videos</h1>
    <p class="lede">Videos from my YouTube channel, with the notes I wrote for them.</p>

    <p>In these videos I explain topics in mathematics, physics and engineering. Under each video, there are
    notes I wrote for it in OneNote.</p>

    <p><a class="btn" href="{CHANNEL_URL}" target="_blank" rel="noopener">Visit the channel</a></p>
""" + "".join(_video(v) for v in VIDEOS)

OUT.mkdir(parents=True, exist_ok=True)
page("index.html", "About", ABOUT)
page("left-to-the-reader.html", "Left to the Reader (Math)", READER, math=True)
page("left-to-the-reader-physics.html", "Left to the Reader (Physics)", PHYSICS, math=True)
page("old-problems.html", "Old Problems", PROBLEMS, math=True)
page("old-notes.html", "Old Notes", OLD_NOTES)
page("youtube-videos.html", "YouTube Videos", VIDEOS_PAGE, math=True)
print("built", sorted(p.name for p in OUT.iterdir()))
