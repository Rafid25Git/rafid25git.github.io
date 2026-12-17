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
    dict(
        anchor="flows-of-vector-fields",  # link: left-to-the-reader.html#flows-of-vector-fields
        slug="flows-of-vector-fields", status="complete",
        title="Flows of Vector Fields: Smoothness, Flow Boxes and Maximal Flows",
        short="Flows of vector fields",
        field="Dynamical systems and global analysis",
        src=AMR + ", &sect;4.1, Thms. 4.1.5, 4.1.14 and 4.1.17, and Supplement 4.1C &middot; 2025",
        overview=r"""
            <p>Section 4.1 of Abraham, Marsden and Ratiu constructs the integral curves and flows of vector
            fields on Banach manifolds: local existence, uniqueness and smoothness (Theorem 4.1.5, with
            Lemmas 4.1.6&ndash;4.1.9), flow boxes and the straightening out theorem (4.1.13&ndash;4.1.14), the
            maximal flow \(F_X\) on its domain \(\mathcal D_X\) (Theorem 4.1.17) and when it is complete, and,
            in Supplement 4.1C, a second proof of smoothness by the implicit function theorem. I filled in the
            steps of these proofs.</p>

            <p><b>How the flow depends on its data.</b> The limit of the Picard iterates satisfies
            \(x(t)=x_0+\int_{t_0}^tX(x(s))\,ds\), but this cannot show that \(x\) is continuous in \(x_0\) or in
            a parameter \(\rho\): when they change, \(x\) itself changes inside the integral, so the argument
            would be circular. Continuity has to come from the uniform convergence of the iterates, each
            continuous in \((x_0,t_0,\rho,t)\), which works because \(X\) is Lipschitz in \(x\) uniformly in
            \(t\) and \(\rho\). For differentiability (Lemma 4.1.9) I proved that a Lipschitz constant \(M\) of
            \(X\) gives \(\|DX(x)\|\le M+1\), so that the variational equation is Lipschitz near \((t_0,x_0)\),
            and wrote out the Gronwall step that gives \(DF_t(x)=\psi(t,x)\). The suspension trick makes
            \(\rho\) a variable of the vector field, so that differentiability in \(\rho\) follows, which a
            uniform limit could not give.</p>

            <p><b>Integral curves.</b> A \(C^k\) field, \(k\ge1\), is locally Lipschitz: \(DX\) is bounded near
            each point, and the mean value inequality on a ball gives the Lipschitz bound. If an integral curve
            on \(]a,b[\) extends continuously to \([a,b]\) and is not constant, then \(X\ne0\) at its ends,
            because the only integral curve through an equilibrium is constant; in the same way, the integral
            curve through a non-equilibrium point never reaches an equilibrium.</p>

            <p><b>Flow boxes and the straightening out theorem.</b> On a Banach space I shrank \(U_0\) and the
            time interval so that each \(F_t\) is a diffeomorphism onto an open set (condition (iv) of
            Definition 4.1.11), so that a flow box exists whenever Theorem 4.1.5 applies. For the straightening
            out theorem I wrote out the construction \(f_0(v,t)=F_t(\psi^{-1}(v,0))\) in a chart with
            \(E=G\oplus\mathbb R\), and chose the time interval so that from every point of the chart domain
            the flow lasts at least twice as long in each direction.</p>

            <p><b>The maximal flow.</b> In the proof that \(\mathcal D_X\) is open (Theorem 4.1.17) I proved that
            an integral curve in a straightening out chart runs from one end of the chart domain to the other:
            if it came back, the chart would not be one-to-one. So consecutive chart domains meet along the
            curve, and the points \(s(i)\) of the proof exist. Then I showed that \(F_X\) is \(C^r\) on all of
            \(\mathcal D_X\), by writing \(F_X(m,t)\) as a composition of flows over pieces of \([0,t]\), each
            inside one flow box.</p>

            <p><b>The second proof, by the implicit function theorem.</b> In Supplement 4.1C the flow is
            \(F=x+\operatorname{ev}(H_\varepsilon(x),t)\). I showed how the evaluation map and the
            \(\Omega\) lemma give its \(C^1\) dependence on \(x\) and its joint continuity, and wrote out the
            induction from a \(C^k\) field to a \(C^k\) flow: \(D\eta_t\) is an integral curve of a \(C^{k-1}\)
            vector field.</p>

            <p><b>Around these.</b> Why the existence and uniqueness proofs are one-sided; why the flow is
            \(C^{k+1}\) in \(t\); why \(DF_t\) is an isomorphism; why \(T\varphi^{-1}((y,t);(0,1))\) lies in a
            different tangent space for each \((y,t)\); the extension past the endpoints in
            Proposition 4.1.19; and the Gronwall bound for \(|f(F_t(m))|\) in Proposition 4.1.21.</p>""",
        used=r"Picard iteration and uniform convergence, Gronwall's inequality, the mean value inequality, the evaluation map and the \(\Omega\) lemma (Proposition 2.4.20 and Supplement 2.4B), the implicit function theorem on spaces of curves, complements of finite-dimensional subspaces.",
        notes_pages=9, notes_desc=NOTES_STD,
        ann_pages=10, ann_desc="Pages 214&ndash;219, 221&ndash;223 and 230 of Abraham&ndash;Marsden&ndash;Ratiu, with my notes in the margins.",
    ),
    dict(
        anchor="vector-bundles-over-banach-manifolds",  # link: left-to-the-reader.html#vector-bundles-over-banach-manifolds
        slug="vector-bundles-banach-manifolds", status="complete",
        title="Vector Bundles over Banach Manifolds: Charts, Fibers and the M&ouml;bius Band",
        short="Vector bundles over Banach manifolds",
        field="Differential geometry (vector bundles)",
        src=AMR + ", &sect;3.4, Defs. 3.4.1&ndash;3.4.5, Props. 3.4.3 and 3.4.6, Examples 3.4.10 and 3.4.13 &middot; 2025",
        overview=r"""
            <p>The first part of Section 3.4 of Abraham, Marsden and Ratiu defines vector bundles over Banach
            manifolds by local vector bundles \(U\times\mathbb F\) and bundle charts, following the pattern of
            manifolds: local vector bundle maps (Definition 3.4.2), the loss of a derivative in
            Proposition 3.4.3, bundle charts and atlases (Definition 3.4.4), the fibers and the zero section
            (Proposition 3.4.6), and the cylinder and the M&ouml;bius band. I proved what the book states
            without proof.</p>

            <p><b>\(C^r\) versus \(C^{r-1}\).</b> Remark A after Proposition 3.4.3 keeps \(u\mapsto h(u,\cdot)\)
            of class \(C^r\) when \(\mathbb F\) is finite dimensional; I proved the isomorphism
            \(L(\mathbb R^n,\mathbb F')\cong\mathbb F'\times\cdots\times\mathbb F'\) that it uses:
            \(A\mapsto(Ae_1,\dots,Ae_n)\) is a linear bijection, and \(|\!|\!|A|\!|\!|=\sum_i\|Ae_i\|\) satisfies
            \(|\!|\!|A|\!|\!|/n\le\|A\|\le n|\!|\!|A|\!|\!|\). For Tromba's example in Remark B, which shows that
            in infinite dimensions the loss cannot be avoided, I computed with \(\varphi=\sin(2\pi nt)\) that
            \(\|h'(1/n)\|\ge1/\sqrt2\) while \(h'(0)=0\), so \(h'\) is not continuous. I also proved that the
            inverse of a bijective local vector bundle map whose base map is a diffeomorphism is again a local
            vector bundle map, by the smoothness of \(A\mapsto A^{-1}\) (Lemma 2.5.5).</p>

            <p><b>Bundle charts cannot be shrunk in the fiber.</b> Unlike a manifold chart, a bundle chart
            \((W,\varphi)\) with \(\varphi(W)=U\times\mathbb F\) can be restricted only to sets
            \(\varphi^{-1}(U'\times\mathbb F)\). I proved this in two ways: restrictions to two subspaces
            \(\mathbb F_1'\) and \(\mathbb F_2'\) would force \(\mathbb F_1'\cap\mathbb F_2'=\mathbb F_1'=\mathbb F_2'\),
            and a restriction to one subspace would give two different fibers at the same point. I also showed
            how bundle charts give manifold charts of \(E\), and that the vector space structure and topology of
            each fiber do not depend on the chart, while its norm does: the fiber is only Banachable.</p>

            <p><b>The M&ouml;bius band.</b> The book states that the graph of the equivalence relation is
            closed and that the projection \(p\) is open, so that the band is Hausdorff. I proved both: along a
            convergent sequence in the graph the integers \(u_n-u_n'\) and the signs \(v_n/v_n'\) must become
            constant, and small boxes contain no two equivalent points. Then I showed that the quotient topology
            is the vector bundle topology, by building the admissible charts from the two standard ones, and
            that a band of finite width \(]a,b[\) is also a vector bundle, through
            \(x\mapsto\ln\frac{x-a}{b-x}\). For Example 3.4.13C I wrote out in charts why the cylinder and the
            M&ouml;bius band are not isomorphic.</p>

            <p><b>Around these.</b> Why \(\varphi_1^{-1}(u_1,0)=\varphi_2^{-1}(u_2,0)\) for overlapping charts;
            why the zero section is a submanifold; and vector bundle maps and the converse in
            Proposition 3.4.12.</p>""",
        used=r"the smoothness of \(A\mapsto A^{-1}\) (Lemma 2.5.5), equivalent norms, the Riemann&ndash;Lebesgue lemma, quotient topologies and closed graphs (Proposition 1.4.10), connectedness and the intermediate value theorem.",
        notes_pages=6, notes_desc=NOTES_STD,
        ann_pages=6, ann_desc="Pages 151, 153&ndash;155, 157 and 159 of Abraham&ndash;Marsden&ndash;Ratiu, with my notes in the margins.",
    ),
    dict(
        anchor="subbundles-kernels-and-ranges",  # link: left-to-the-reader.html#subbundles-kernels-and-ranges
        slug="subbundles-kernels-ranges", status="complete", corrects=True,
        title="Subbundles: Kernels, Ranges, Exact Sequences and Tensorial Constructions",
        short="Subbundles",
        field="Differential geometry (vector bundles)",
        src=AMR + ", &sect;3.4, Defs. 3.4.14&ndash;3.4.23 and Props. 3.4.17&ndash;3.4.26 &middot; 2025",
        overview=r"""
            <p>The second part of Section 3.4 of Abraham, Marsden and Ratiu treats sections and subbundles
            (Definitions 3.4.14&ndash;3.4.16), quotient bundles (Proposition 3.4.17), the kernel and range of a
            vector bundle map over the identity (Proposition 3.4.18), split exact sequences (3.4.19&ndash;3.4.21
            and 3.4.26), and tensorial constructions such as the Whitney sum, the bundles of linear maps and the
            dual bundle (3.4.22&ndash;3.4.25). I filled in the proofs that the book sketches or leaves out.</p>

            <p class="fix"><b>Correction to the book.</b> Right after noting that a subbundle has the same base
            as the bundle, the book says that \(\gamma_k(\mathbb R^n)\) is a subbundle of both
            \(\gamma_k(\mathbb R^{n+1})\) and \(\gamma_{k+1}(\mathbb R^{n+1})\). Their bases are different
            Grassmannians, so in the sense of Definition 3.4.16 it is not; it lies inside the two bundles only
            through the inclusions that the book gives.</p>

            <p><b>A subbundle is a closed submanifold.</b> The book states this without proof. I proved it with
            the manifold charts of \(E\) built from its vector bundle charts: every point outside the subbundle
            lies in a chart domain that misses it. For the Grassmann bundles I found, in each case, the charts
            \(L(F,G)\times F\) of the bigger bundle that restrict to all the charts of
            \(\gamma_k(\mathbb R^n)\).</p>

            <p><b>Kernels and ranges of vector bundle maps.</b> In Proposition 3.4.18 I showed how to choose the
            same chart of the base for both bundles; why the local form
            \(f_{\varphi\psi}(u,(f_1,f_2))=(u,(\chi(u)f_2,0))\) is what makes \(\ker f\) and
            \(\operatorname{range}f\) subbundles; why the blocks \(a(u'),b(u'),c(u'),d(u')\) of
            \(f_{\varphi\psi}\) are continuous linear maps, so that if \(b(u')\) is an isomorphism at \(u\) it
            stays one near \(u\); and why the matrix equation of the proof gives the form
            \(\begin{pmatrix}0&amp;0\\0&amp;I\end{pmatrix}\).</p>

            <p><b>Exact sequences and tensorial constructions.</b> I followed the definitions of split fiber
            exact and bundle exact sequences, and the proof that a short exact sequence splits exactly when
            \(F\cong E\oplus G\) (Proposition 3.4.26). For a tensorial construction \(\Omega\) I explained what
            its input is, a family of linear maps, how it acts on the fibers, and why the overlap maps of
            \(\Omega E\) are smooth: \(u\mapsto L(E_1'',E_2'')\) is \(C^\infty\) because the overlap maps of each
            bundle are local vector bundle isomorphisms, and \(\Omega\) is \(C^\infty\) on spaces of linear
            maps.</p>

            <p><b>Around these.</b> Why the sections form a vector space and the zero section lies in every
            subbundle; the charts of the quotient bundle \(E/F\); and why the kernel and the range of the local
            representative are closed.</p>""",
        used=r"split subspaces and closed complements, the openness of the set of isomorphisms, block matrices of operators, the isomorphism \(L(\mathbb R^k,\mathbb F)\cong\mathbb F^k\), products of spaces of linear maps (Proposition 2.2.4).",
        notes_pages=5, notes_desc=NOTES_STD,
        ann_pages=5, ann_desc="Pages 160&ndash;162, 164 and 165 of Abraham&ndash;Marsden&ndash;Ratiu, with my notes in the margins.",
    ),
    dict(
        anchor="inverse-function-theorem-in-banach-spaces",  # link: left-to-the-reader.html#inverse-function-theorem-in-banach-spaces
        slug="inverse-function-theorem-banach", status="complete",
        title="The Inverse Function Theorem in Banach Spaces",
        short="The inverse function theorem in Banach spaces",
        field="Calculus on Banach spaces",
        src=AMR + ", &sect;2.5, Thms. 2.5.2&ndash;2.5.10 and Example 2.5.11 &middot; 2024",
        overview=r"""
        <p>Section 2.5 of Abraham, Marsden and Ratiu proves the inverse mapping theorem in Banach spaces
        (Theorem 2.5.2), estimates the size of the neighbourhoods (Proposition 2.5.6), derives the implicit
        function theorem from the augmented map (Theorem 2.5.7), proves the local surjectivity and local
        injectivity theorems (Theorems 2.5.9 and 2.5.10), and applies them to a differential equation
        (Example 2.5.11). I filled in the steps that the book leaves out, and proved two results that it
        does not state.</p>

        <p><b>The converse, and a stronger result.</b> If \(f\) is a \(C^r\) diffeomorphism near \(x_0\),
        then \(Df(x_0)\) is an isomorphism of Banach spaces: the chain rule applied to \(f\circ f^{-1}=I\)
        and \(f^{-1}\circ f=I\) makes \(Df(x_0)\) one-to-one and onto, with a continuous inverse. The proof
        uses only that \(f^{-1}\) is differentiable. So for a \(C^r\) map with a differentiable local
        inverse, \(Df(x_0)\) is an isomorphism, and by Theorem 2.5.2 the inverse is automatically
        \(C^r\).</p>

        <p><b>Why an invertible derivative everywhere is not enough.</b> The book remarks that \(f\) need
        not be invertible on \(U\) even when \(Df(u)\) is invertible at every point. I compared this with
        the Hadamard&ndash;L&eacute;vy theorem. The local inverses cannot be put together into one, because
        two points of \(U\) can have the same image, and then their neighbourhoods are mapped onto
        overlapping balls; \(f\) has to be a homeomorphism to begin with, which the
        Hadamard&ndash;L&eacute;vy theorem does not need.</p>

        <p><b>Local surjectivity.</b> In the proof of Theorem 2.5.9 I wrote out the iteration in the
        quotient space \(E/\ker Df(u_0)\): the norm of \(L_n-L_{n-1}\) as an infimum over a coset; the
        &ldquo;decisive requirement&rdquo; \(\|y-f(u_0+h_0)\|\le\tfrac14\|T^{-1}\|^{-1}\|h_0\|\), which halves
        each step; why \(h_0=0\) is the case that matters; and why \(\|h_n\|\le2\|h_1\|\) keeps every
        iterate in \(U\), so that a whole ball around \(f(u_0)\) lies in the image.</p>

        <p><b>The splitting \(E=\operatorname{range}Dg(y_0)\oplus\ker Df(x_0)\).</b> For a local right
        inverse \(g\) of \(f\), \(f(g(y))=y\), the chain rule gives \(Df(x_0)\circ Dg(y_0)=I\). From this I
        proved that the range of \(Dg(y_0)\) meets \(\ker Df(x_0)\) only in 0, and that every \(e\in E\) is
        \(e'+(e-e')\) with \(e'=Dg(y_0)Df(x_0)e\) in the range and \(e-e'\) in the kernel. For
        Example 2.5.11 I proved that the functions with integral 0 form a closed complement of the
        constants.</p>

        <p><b>Around these.</b> Why \(Df(x)^{-1}\) is bounded near \(x_0\) in finite dimensions, and the
        nested discs in Proposition 2.5.6; why the derivative of the augmented map is bijective;
        Corollary 2.5.8, and why a map whose derivative is onto at every point is open; the convergence of
        the cosets \(L_n\); and the constants of the local injectivity theorem.</p>""",
        used=r"quotient Banach spaces and the quotient norm, the Banach isomorphism theorem, the smoothness of inversion \(A\mapsto A^{-1}\) on \(GL(E,F)\), the Hadamard&ndash;L&eacute;vy theorem, compactness of closed balls in finite dimensions, closed complements in Banach spaces.",
        notes_pages=4, notes_desc=NOTES_STD,
        ann_pages=5, ann_desc="Pages 102, 105 and 108&ndash;110 of Abraham&ndash;Marsden&ndash;Ratiu, with my notes in the margins.",
    ),
    dict(
        anchor="higher-order-tangents-and-the-tangent-bundle",  # link: left-to-the-reader.html#higher-order-tangents-and-the-tangent-bundle
        slug="higher-order-tangents-tangent-bundle", status="complete",
        title=r"Higher-Order Tangents, the \(C^r\) Chain Rule and the Tangent Bundle",
        short="Higher-order tangents and the tangent bundle",
        field="Calculus on Banach spaces and differential geometry",
        src=AMR + ", &sect;2.4, Thm. 2.4.3, and &sect;3.3, Thm. 3.3.10 &middot; 2023",
        overview=r"""
        <p>Section 2.4 of Abraham, Marsden and Ratiu introduces the tangent of a map,
        \(Tf(u,e)=(f(u),Df(u)\cdot e)\), and the \(C^r\) composite mapping theorem,
        \(T^r(g\circ f)=T^rg\circ T^rf\) (Theorem 2.4.3). Section 3.3 builds the tangent bundle: tangent
        vectors as classes of curves, the tangent space \(T_mM\), the manifold structure of \(TM\)
        (Theorem 3.3.10), and then the tangent bundle of \(TM\) itself. I proved the steps that the book
        states without proof, for manifolds modelled on Banach spaces.</p>

        <p><b>Higher tangents and the \(C^r\) chain rule.</b> I derived \(T^r(g\circ f)=T^rg\circ T^rf\)
        from \(T(g\circ f)=Tg\circ Tf\) by induction, writing \(T^r(g\circ f)(u,e_1,\dots,e_r)\) as
        \(\big(T^{r-1}(g\circ f)(u,e_1,\dots,e_{r-1}),\,DT^{r-1}(g\circ f)(u,e_1,\dots,e_{r-1})\cdot e_r\big)\).
        I proved the remainder estimate of the chain rule, \(o\big(Df(u)\cdot e+o(e)\big)=o(e)\), with
        explicit \(\varepsilon\)-arguments, and that \(g\circ f\) is \(C^r\), by induction from
        \(D(g\circ f)=\varphi\circ\big((Dg\circ f)\times Df\big)\), where the composition map
        \(\varphi(B,A)=B\circ A\) is \(C^\infty\).</p>

        <p><b>The vector space \(T_mM\).</b> The book only says that \(T_mM\) has a vector space
        structure defined through charts. For two classes \([c_1]_m\) and \([c_2]_m\) I used a ball inside
        a chart to build a \(C^1\) curve through \(m\) whose derivative in the chart is the sum of theirs,
        and \(a[c]_m\) from the curve \(c(at)\); the result does not depend on the chart. Then I proved that
        \(T_mf\) is linear and that \(Tf\) is well defined.</p>

        <p><b>The manifold \(TM\).</b> I showed that \(Tf\) is \(C^{r-1}\) in local charts, with
        \((Tf)^{-1}=T(f^{-1})\) also \(C^{r-1}\); that the charts \(T\varphi\) are compatible, their overlaps
        \(T(\varphi\circ\psi^{-1})\) being \(C^r\) diffeomorphisms; and why the chart images are open and
        the projection \(\tau_M\) is \(C^\infty\) in charts.</p>

        <p><b>The tangent bundle of \(TM\).</b> I worked out \(T(T\varphi)\), with its four components, and
        why \(T^r\varphi\) has \(2^r\): the first half is the point and the second half its derivative
        along the curve. \(T(TM)\) has two natural maps onto \(TM\), its own projection \(\tau_{TM}\) and
        the tangent \(T\tau_M\) of the projection of \(TM\). On a handwritten page I proved that their local
        representatives are \((u,e,e_1,e_2)\mapsto(u,e)\) and \((u,e,e_1,e_2)\mapsto(u,e_1)\), and I
        proved the second again through \(T(\varphi\circ\tau_M\circ T\varphi^{-1})\).</p>

        <p><b>Around these.</b> Why the tangent spaces \(T_mM\) are disjoint and the map
        \(i(u,e)=[c_{u,e}]_u\) is a bijection; the local representative of \(Tf\) (Proposition 3.3.11); and
        the tangent maps of the projections of a product, which identify \(T(M_1\times M_2)\) with
        \(TM_1\times TM_2\) (Proposition 3.3.12).</p>""",
        used=r"the smoothness of the composition map \((B,A)\mapsto B\circ A\), derivatives of product maps (Proposition 2.3.6), the inverse function theorem, compatible atlases and local representatives (Proposition 3.2.7).",
        notes_pages=8, notes_desc=NOTES_STD,
        ann_pages=6, ann_desc="Pages 75&ndash;76, 144, 146 and 147 of Abraham&ndash;Marsden&ndash;Ratiu with my notes, and my handwritten page on the two projections of T(TM).",
    ),
    dict(
        anchor="lebesgue-measure-from-riesz",  # link: left-to-the-reader.html#lebesgue-measure-from-riesz
        slug="lebesgue-measure-riesz", status="complete",
        title="Lebesgue Measure from the Riesz Representation Theorem",
        short="Lebesgue measure from the Riesz theorem",
        field="Measure theory",
        src=RUDIN + ", 2.19 and Thm. 2.20 &middot; 2022",
        overview=r"""
            <p>In 2.19&ndash;2.20 of Rudin's <i>Real and Complex Analysis</i>, Lebesgue measure on
            \(\mathbb R^k\) is constructed by applying the Riesz representation theorem to
            \(\Lambda f=\lim_n2^{-nk}\sum_{x\in P_n}f(x)\), the limit of Riemann sums over the dyadic grid, and
            its properties are proved: \(m(W)=\operatorname{vol}(W)\) for \(k\)-cells, regularity, translation
            invariance, the uniqueness of translation-invariant measures up to a constant, and
            \(m(T(E))=\Delta(T)m(E)\) for linear maps \(T\). I filled in the proofs, and proved two further
            results on handwritten pages.</p>

            <p><b>The existence of \(\Lambda f\).</b> I wrote out the uniform continuity step, choosing \(N\) so
            that a box of \(\Omega_N\), whose diagonal is \(\sqrt k\,2^{-N}\), is small enough; showed why
            \(\Lambda_ng=\Lambda_Ng\) for \(n>N\) when \(g\) is constant on the boxes of \(\Omega_N\); and on two
            notebook pages checked the estimate \(\Lambda_Nh-\Lambda_Ng\lt \varepsilon\operatorname{vol}(W)\) in
            \(\mathbb R^2\) by counting the boxes that cover a rectangle \(W\).</p>

            <p><b>From boxes to all Borel sets.</b> For \(m(W)=\operatorname{vol}(W)\) I explained why the
            closures of the sets \(E_r\) are compact and why \(\operatorname{vol}(E_r)\le\operatorname{vol}(W)\).
            The book observes that a positive Borel measure equal to \(m\) on boxes equals \(m\) on all Borel
            sets; I gave the argument, first for bounded closed sets through complements inside an open box,
            then for all Borel sets through the approximation \(F\subset E\subset V\) of Theorem 2.17. In the
            same way I proved (d), that a translation-invariant \(\mu\) is \(cm\) on all Borel sets, through
            \(F_\sigma\) and \(G_\delta\) sets, and that a set lying in a lower-dimensional coordinate subspace
            has measure 0.</p>

            <p><b>Translation invariance for all Borel sets.</b> On two handwritten pages I proved
            \(m(E+x)=m(E)\) directly: for open sets, as disjoint unions of open boxes and a null set; for closed
            sets, by complements; for \(G_\delta\) sets, as decreasing limits; for \(F_\sigma\) sets, as
            complements of \(G_\delta\) sets; and then for every Borel set, which lies between an \(F_\sigma\)
            and a \(G_\delta\) set.</p>

            <p><b>Riemann integrals are Lebesgue integrals.</b> On two more handwritten pages I proved that a
            bounded Riemann integrable function \(f\) is measurable, because it is continuous outside a null
            set, so that \(f^{-1}(O)\) is an open set together with part of a null set; and that the two
            integrals agree, by approximating \(f\) from below with lower step functions, whose Riemann and
            Lebesgue integrals are equal, and passing to the limit with the monotone convergence theorem.</p>

            <p><b>Around these.</b> Why the boxes of \(\Omega_n\) and \(\Omega_r\) are nested or disjoint, and why
            every open set is the union of the boxes inside it (2.19(d)).</p>""",
        used=r"the Riesz representation theorem (Theorem 2.14), uniform continuity on compact sets, the regularity theorems 2.17 and 2.18, \(F_\sigma\) and \(G_\delta\) sets, open sets as countable disjoint unions of boxes, Lebesgue's criterion for Riemann integrability, the monotone convergence theorem.",
        notes_pages=6, notes_desc=NOTES_STD,
        ann_pages=9, ann_desc="Pages 50&ndash;52 of Rudin with my notes, two photographed notebook pages on the estimate for &Lambda;<sub>N</sub>h &minus; &Lambda;<sub>N</sub>g, and four handwritten pages on translation invariance and on Riemann and Lebesgue integrals.",
    ),
    dict(
        anchor="submersions-immersions-and-transversality",  # link: left-to-the-reader.html#submersions-immersions-and-transversality
        slug="submersions-immersions-transversality", status="complete", corrects=True,
        title="Submersions, Immersions, Transversality and Quotient Manifolds",
        short="Submersions, immersions and transversality",
        field="Differential geometry (submanifolds and transversality)",
        src=AMR + ", &sect;3.5, Thms. 3.5.4, 3.5.7 and 3.5.12, Props. 3.5.16&ndash;3.5.23 &middot; 2025",
        overview=r"""
            <p>Section 3.5 of Abraham, Marsden and Ratiu proves the submersion and immersion theorems on Banach
            manifolds (Theorems 3.5.4 and 3.5.7), the transversal mapping theorem (3.5.12), the theory of
            subimmersions (3.5.16&ndash;3.5.19), and the basic facts on quotient manifolds
            (3.5.20&ndash;3.5.24). I filled in the proofs, and found an assumption that one of them needs.</p>

            <p class="fix"><b>Correction to the book.</b> The proof of Proposition 3.5.19 takes \(T_mf\) to map
            \(T_m(f^{-1}(P))\) onto \(T_{f(m)}P\) and writes \(T_m(f^{-1}(P))=\ker T_mf\oplus C_m\). On a Banach
            manifold the kernel of \(T_mf\) need not split, so the complement \(C_m\) need not exist. I added the
            assumption that \(\ker T_mf\) splits, and completed the proof under it.</p>

            <p><b>Submersions and immersions.</b> For the submersion theorem I built the chart in which \(f\)
            becomes \((u,v)\mapsto v\) from the local onto theorem, proved in it that \(f^{-1}(n)\) is closed,
            and showed that its codimension is well defined even when different components of \(M\) have
            different model spaces. For the immersion theorem I proved the equivalences, and explained why
            \(f(U)\) being a submanifold does not make \(f(M)\) one: in the figure eight four directions meet at
            one point, which no chart of a one-dimensional space allows. When \(f\) is open, \(f(M)\) is a
            submanifold.</p>

            <p><b>The transversal mapping theorem.</b> I proved that \(p_2\circ T_m(\psi\circ f|U)\) is onto,
            from the transversality condition (T1); the identity
            \(f^{-1}(V\cap P)=(p_2\circ\psi\circ f|U)^{-1}(0)\); and the step from local to global: the charts in
            which \(f^{-1}(P\cap V)\) is a submanifold restrict to charts in which \(f^{-1}(P)\) is one.</p>

            <p><b>Subimmersions.</b> I proved both directions of Proposition 3.5.16(i): a subimmersion
            \(f=j\circ s\) has charts with \(f_{\varphi\psi}(x,y)=(x,0)\), found by changing only the input chart
            of \(s\) and the output chart of \(j\); and conversely such charts give a submanifold through which
            \(f\) factors as a submersion followed by an inclusion. I also wrote out the charts of the
            subimmersion theorem and of the fibration theorem.</p>

            <p><b>Quotient manifolds.</b> I proved that the induced map \(\hat g\) on \(M/R\) is unique, and that
            for a submersion \(f\) the induced map \(\hat f:M/R\to f(M)\) is bijective, open and continuous,
            hence a homeomorphism, so that \(M/R\) gets the differentiable structure of \(f(M)\) and \(\pi\) is a
            submersion. For the base of a vector bundle I computed \(D\pi\) and showed that it is onto with split
            kernel.</p>

            <p><b>Around these.</b> The example in which condition (T1) fails, and why, in finite dimensions, a
            map is a subimmersion exactly when its rank is constant on each component
            (Proposition 3.5.16(ii)).</p>""",
        used=r"the local onto and local immersion theorems (2.5.12&ndash;2.5.13), split subspaces and the fundamental isomorphism theorem (2.2.19), the constant rank theorem (2.5.15), quotient topologies and open maps, connectedness.",
        notes_pages=6, notes_desc=NOTES_STD,
        ann_pages=7, ann_desc="Pages 176, 179, 181 and 183&ndash;186 of Abraham&ndash;Marsden&ndash;Ratiu, with my notes in the margins.",
    ),
    dict(
        anchor="hadamard-levy-global-inverse-function-theorem",  # link: left-to-the-reader.html#hadamard-levy-global-inverse-function-theorem
        slug="hadamard-levy-theorem", status="complete",
        title="The Hadamard&ndash;L&eacute;vy Global Inverse Function Theorem",
        short="The Hadamard&ndash;L&eacute;vy theorem",
        field="Calculus on Banach spaces (global analysis)",
        src=AMR + ", &sect;2.5, Thm. 2.5.17, Lemmas 2.5.18&ndash;2.5.19 and Cor. 2.5.20 &middot; 2025",
        overview=r"""
            <p>At the end of Section 2.5, Abraham, Marsden and Ratiu prove the Hadamard&ndash;L&eacute;vy theorem
            (Theorem 2.5.17): a \(C^k\) map \(f:E\to F\) of Banach spaces whose derivative is an isomorphism at
            every point, with \(\|Df(x)^{-1}\|\le M\), is a \(C^k\) diffeomorphism of \(E\) onto \(F\). The proof
            lifts paths and homotopies from \(F\) to \(E\) through three results: uniqueness of lifts (2.5.18),
            homotopy lifting (2.5.19) and path lifting (2.5.20). I filled in the steps of these proofs.</p>

            <p><b>The one-dimensional case.</b> For \(f:\mathbb R\to\mathbb R\) with \(1/|f'(x)|\lt M\), I showed
            why \(f'\) cannot change sign: a continuous \(f'\) taking both signs on the connected line would pass
            through 0, contradicting \(|f'(x)|>1/M\); and why \(f(\mathbb R)\) is an interval.</p>

            <p><b>The lifting lemmas.</b> In the uniqueness lemma I showed why the sets \(\{\psi=\psi'\}\) and
            \(\{\psi\ne\psi'\}\) are both open, by the local injectivity of \(f\) and the Hausdorff property. In
            the homotopy lifting lemma I explained why \(t\mapsto\partial_tH\) extends continuously to \([0,1]\)
            and is bounded; why the bound on \(\partial_tK=Df(K)^{-1}\partial_tH\) has to come from the
            hypothesis \(\|Df^{-1}\|\le M\), since compactness gives it only for \(t\lt \alpha\); and how
            \(K(\alpha,s)\) is defined as a limit.</p>

            <p><b>Why \(K(0,s)=x_0\) for all \(s\).</b> The book derives this in one sentence from compactness and
            the local injectivity of \(f\). I proved it: \(f(K(0,s))=H(0,s)=y_0\), so on each of finitely many
            neighbourhoods on which \(f\) is injective, covering the compact set \(K(0,[0,1])\), the map
            \(s\mapsto K(0,s)\) is locally constant; so \(K(0,[0,1])\) is a finite set, and as the continuous
            image of the connected \([0,1]\) it is a single point.</p>

            <p><b>Around these.</b> Why the derivative of a path extends continuously to the closed interval when
            it is uniformly continuous, and the covering by local inverses in the step that extends \(K\) beyond
            \(\alpha\).</p>""",
        used=r"connectedness and the intermediate value property, the Hausdorff property, compactness and finite subcovers, local injectivity from the inverse function theorem, the continuity of \(A\mapsto A^{-1}\) (Lemma 2.5.5), uniform continuity and continuous extension.",
        notes_pages=3, notes_desc=NOTES_STD,
        ann_pages=3, ann_desc="Pages 117&ndash;119 of Abraham&ndash;Marsden&ndash;Ratiu, with my notes in the margins.",
    ),
    dict(
        anchor="lie-brackets-and-lie-derivatives",  # link: left-to-the-reader.html#lie-brackets-and-lie-derivatives
        slug="lie-brackets-lie-derivatives", status="complete",
        title=r"Lie Brackets and Lie Derivatives on \(C^r\) Manifolds",
        short="Lie brackets and Lie derivatives",
        field="Differential geometry (Lie derivatives)",
        src=AMR + ", &sect;4.2, Def. 4.2.20 and Prop. 4.2.21, and &sect;&sect;6.3&ndash;6.4, Thms. 6.3.2 and 6.4.1 &middot; 2025",
        overview=r"""
            <p>Abraham, Marsden and Ratiu define the Jacobi&ndash;Lie bracket of vector fields dynamically, as
            \([X,Y]=\frac{d}{dt}\big|_{t=0}F_t^*Y\) (Definition 4.2.20), extend it to time-dependent fields
            (4.2.32), build the Lie derivative on the whole tensor algebra algebraically (Theorem 6.3.2), and
            identify it with the dynamic one (Theorem 6.4.1). I worked out what holds on \(C^r\) manifolds and
            how many derivatives each operation loses.</p>

            <p><b>A flow preserves its own field.</b> I proved \((F_s^X)_*X=X\) in two ways: from
            Proposition 4.2.4 and the group property, and directly, by differentiating \(F_{t+s}=F_t\circ F_s\)
            in \(s\) at \(s=0\), which gives \(X\circ F_t=TF_t\circ X\). The direct proof also shows why this
            fails for a time-dependent field.</p>

            <p><b>The bracket from the flow, and the derivative count.</b> From the flow, using
            \(F(F(m,t),-t)=m\), I derived
            \(\frac{d}{dt}\big|_{t=0}F_t^*Y[f]=df\cdot dY\cdot X-df\cdot dX\cdot Y\), and, by adding the
            symmetric second derivatives of \(f\), \(X[Y[f]]-Y[X[f]]\); this holds for every \(f\in C^r\),
            \(r\ge2\), and \(C^1\) fields \(X,Y\). Then I worked out why Proposition 4.2.21 uses \(C^{r+1}\)
            functions: \([X,Y]\) is \(C^{r-1}\) by its explicit form, while for \(f\in C^r\) the terms
            \(X[Y[f]]\) and \(Y[X[f]]\) contain second derivatives of \(f\) and are only \(C^{r-2}\); for
            \(f\in C^{r+1}\) every term is \(C^{r-1}\). On a \(C^\infty\) manifold one can define the bracket
            through the derivation \([L_X,L_Y]\), but on a \(C^r\) manifold one has to start from the dynamic
            definition.</p>

            <p><b>The time-dependent bracket.</b> I proved the identity
            \(\frac{d}{dt}F_{t,s}^*\big(Y[F_{s,t}^*f]\big)=F_{t,s}^*\big([X_t,Y][F_{s,t}^*f]\big)\), which gives
            \(\frac{d}{dt}F_{t,s}^*Y=F_{t,s}^*[X_t,Y]\), and the backward equation for \(F_{s,t}\).</p>

            <p><b>Lie derivatives of tensor fields.</b> I showed why \(L_X\alpha\) is a well-defined covector
            field, since it depends on \(Y\) only through \(Y(m)\); found the hypothesis that Theorem 6.3.2 needs
            for \(D\alpha\) to be well defined through Proposition 6.2.20, that
            \((E_U(\alpha\cdot X)-\alpha\cdot F_UX)(m)\) depends only on \(X(m)\); and counted derivatives: for
            \(C^{k+2}\) tensor fields, \(Dt\) is \(C^k\). In Section 6.4 I showed that the dynamic formula
            \(\frac{d}{d\lambda}\big|_{\lambda=0}F_\lambda^*t\) loses only one derivative, so \(L_Xt\) is
            \(C^{k-1}\), not just \(C^{k-2}\), exactly like the bracket.</p>

            <p><b>Around these.</b> Contractions of tensors, and why the Hahn&ndash;Banach theorem gives the
            uniqueness in Theorem 6.3.2.</p>""",
        used=r"flows and their group property (4.1.12 and 4.1.17), push-forwards and pull-backs of vector fields, the symmetry of second derivatives, derivations and vector fields (4.2.15&ndash;4.2.16), the Hahn&ndash;Banach theorem, tensor fields as \(\mathcal F(M)\)-multilinear maps (6.2.20), local vector bundle maps (3.4.3).",
        notes_pages=5, notes_desc=NOTES_STD,
        ann_pages=7, ann_desc="Pages 236&ndash;237, 245, 250, 359&ndash;360 and 367 of Abraham&ndash;Marsden&ndash;Ratiu, with my notes in the margins.",
    ),
    dict(
        anchor="riesz-representation-theorem-and-regularity",  # link: left-to-the-reader.html#riesz-representation-theorem-and-regularity
        slug="riesz-representation-regularity", status="complete",
        title="The Riesz Representation Theorem and the Regularity of Borel Measures",
        short="The Riesz representation theorem and regularity",
        field="Measure theory",
        src=RUDIN + ", Thms. 2.14&ndash;2.18 &middot; 2022",
        overview=r"""
        <p>Theorem 2.14 of Rudin's <i>Real and Complex Analysis</i> is the Riesz representation theorem:
        every positive linear functional \(\Lambda\) on \(C_c(X)\), for a locally compact Hausdorff space
        \(X\), is integration against a unique measure \(\mu\) with regularity properties on compact and open
        sets. The measure is built from \(\Lambda\) itself, in ten steps. Theorems 2.17 and 2.18 then show
        that the measure is regular when \(X\) is \(\sigma\)-compact, and that every Borel measure that is
        finite on compact sets is regular when every open set is \(\sigma\)-compact. I filled in the steps
        of the proof that the book passes over quickly.</p>

        <p><b>The steps of the proof.</b> I explained why (a) forces (b), and which of (a)&ndash;(d) the
        uniqueness proof uses; the choices in Steps II and III, and why not every open set lies in
        \(\mathfrak M_F\); the open set \(K_2^c\) behind the additivity on disjoint compact sets, and the
        compact sets \(H_i\) and the limit in Step IV; and the passage to complex \(f\) in Step X, where
        \(f\in L^1(\mu)\) follows from \(\int|f|\,d\mu\le\int(|u|+|v|)\,d\mu\).</p>

        <p><b>Regularity, and open sets of \(\mathbb R^k\).</b> In Theorem 2.17 I wrote out why every set
        in \(\mathfrak M\) is inner regular when \(X\) is \(\sigma\)-compact. For Theorem 2.18 I gave two
        proofs that every open set in \(\mathbb R^k\) is a countable union of compact sets: with closed
        rational boxes, and with closed balls with rational centres and radii.</p>

        <p><b>Around these.</b> The sets \(E_i\), \(V_i\) and the functions \(h_if\) in Step X, and the
        arithmetic of its final estimate; why a \(\sigma\)-compact set is inner regular; and a proof,
        through the measure \(\theta\) that represents \(f\mapsto\int fh\,d\mu\), that the measure
        \(dm=h\,d\mu\) on an open set of \(\mathbb R^k\) is regular when \(\mu\) is and
        \(\int_Kh\,d\mu\lt \infty\) for every compact \(K\).</p>""",
        used=r"Urysohn's lemma and partitions of unity (Theorem 2.13), the monotone convergence theorem, smooth functions with compact support increasing to the characteristic function of an open set (Rudin, <i>Functional Analysis</i>, p. 150), the density of the rational points in \(\mathbb R^k\).",
        notes_pages=6, notes_desc=NOTES_STD,
        ann_pages=6, ann_desc="Pages 41, 43&ndash;44 and 46&ndash;48 of Rudin, with my notes in the margins.",
    ),
    dict(
        anchor="symplectic-group-and-hamiltons-equations",  # link: left-to-the-reader.html#symplectic-group-and-hamiltons-equations
        slug="symplectic-group-hamiltons-equations", status="complete",
        title="The Symplectic Group, Canonical Symplectic Forms and Hamilton&rsquo;s Equations",
        short="The symplectic group and Hamilton&rsquo;s equations",
        field="Symplectic geometry and Lie groups",
        src=AMR + ", &sect;5.2, Props. 5.2.13&ndash;5.2.14, and &sect;9.1, Prop. 9.1.6 and Cor. 9.1.7 &middot; 2026",
        overview=r"""
        <p>Section 5.2 of Abraham, Marsden and Ratiu introduces the real symplectic group
        \(Sp(2n,\mathbb R)\) and its Lie algebra, proves the symplectic eigenvalue theorem
        (Propositions 5.2.13 and 5.2.14), and explains that the symplectic matrices are exactly the linear
        changes of variables that keep Hamilton's equations in Hamiltonian form. Section 9.1 moves this to
        manifolds: the canonical forms \(\theta\) and \(\omega=-d\theta\) on a cotangent bundle, symplectic
        maps and cotangent lifts, and Hamilton's equations \(i_{X_H}\omega=dH\). I proved the statements
        that the book leaves to the reader.</p>

        <p><b>Symplectic matrices and their eigenvalues.</b> I proved that \(A^T\) is symplectic when \(A\)
        is. In the symplectic eigenvalue theorem I showed, by reversing the roles of \(\lambda_0\) and
        \(1/\lambda_0\), that \(1/\lambda_0\) has exactly the multiplicity of \(\lambda_0\), and, by counting
        the \(2n\) eigenvalues with multiplicity, that \(+1\) and \(-1\) together occur an even number of
        times. For an infinitesimally symplectic \(A\) I proved that \(\operatorname{trace}A=0\), that
        \(-\lambda_0\) has the multiplicity of \(\lambda_0\), and, by the same counting, that 0 has even
        multiplicity.</p>

        <p><b>How Hamilton's equations transform.</b> For a change of variables \(w=f(z)\) whose Jacobian
        is \(A^T\), I derived \(\operatorname{grad}_zH=A\operatorname{grad}_wH\) and
        \(\dot w=A^TJA\operatorname{grad}_wH\), so the equations keep Hamilton's form exactly when \(A\) is
        symplectic. In the book's linear example I showed that \(\operatorname{grad}H(z)=Bz\) and
        \(H'(w)=H(A^{-1}w)\).</p>

        <p><b>The canonical forms on \(T^*Q\).</b> In a chart I computed
        \(\theta(x,\alpha)\cdot(e,\beta)=\alpha(e)\) and \(\omega=-d\theta\), and proved that \(\omega\) is
        weakly nondegenerate, and strongly nondegenerate when the model space \(E\) is reflexive. For
        cotangent lifts I derived \(p_j=(\partial Q^i/\partial q^j)P_i\).</p>

        <p><b>Isometries, without the inverse metric.</b> For an isometry \(f:Q_1\to Q_2\) of weak
        (pseudo-)Riemannian metrics, I proved \((Tf)^*\Theta_2=\Theta_1\) from
        \(T^*f\circ g_2^\flat\circ Tf=g_1^\flat\), so that \(Tf\) is symplectic; the book's proof uses the
        inverse \(g_2^\sharp\) of the metric. I also explained why \(i_{X_H}\omega=dH\) needs no coordinates,
        and why a change of the coordinates \(q^i\) keeps the form of Hamilton's equations.</p>

        <p><b>Around these.</b> Why \(\det J=1\), and why \(J\) is a regular value of
        \(A\mapsto A^TJA\), so that \(Sp(2n,\mathbb R)\) is a closed submanifold of \(GL(2n,\mathbb R)\);
        and why a strong metric and a reflexive model space make \(\Omega\) strongly nondegenerate.</p>""",
        used=r"characteristic polynomials and the fundamental theorem of algebra, regular values and submanifolds, the inverse function theorem, the exterior derivative of forms on Banach spaces, the Hahn&ndash;Banach theorem, the canonical map \(E\to E^{**}\) and reflexivity, pull-backs of forms, the Poincar&eacute; lemma.",
        notes_pages=6, notes_desc=NOTES_STD,
        ann_pages=7, ann_desc="Pages 314, 316&ndash;317, 319 and 532&ndash;534 of Abraham&ndash;Marsden&ndash;Ratiu, with my notes in the margins.",
    ),
    dict(
        anchor="change-of-variables-formula",  # link: left-to-the-reader.html#change-of-variables-formula
        slug="change-of-variables", status="complete",
        title="Differentiable Transformations and the Change of Variables Formula",
        short="The change of variables formula",
        field="Measure theory and real analysis",
        src=RUDIN + ", &sect;&sect;7.23&ndash;7.26 &middot; 2023",
        overview=r"""
        <p>Theorem 7.24 of Rudin's <i>Real and Complex Analysis</i> says that a map \(T\) of
        \(\mathbb R^k\) that is differentiable at \(x\) changes the measure of small balls around \(x\) by
        the factor \(|\det T'(x)|\). Its proof treats separately the case where \(T'(x)\) is invertible,
        with a topological lemma (7.23) that comes from Brouwer's fixed point theorem, and the singular
        case. Theorem 7.26 puts this together into the change of variables formula
        \(\int_Yf\,dm=\int_X(f\circ T)|J_T|\,dm\), and the book derives from it a formula for a monotone
        absolutely continuous substitution. I filled in the steps of these proofs.</p>

        <p><b>Lemma 7.23 on any ball.</b> The lemma is stated for the unit ball but used in the proof of
        Theorem 7.24 for \(B(0,r)\). I extended it to \(B(0,r)\) by rescaling, with
        \(P(x')=F(rx')/r\).</p>

        <p><b>The singular case of Theorem 7.24.</b> When \(A=T'(0)\) is not one-to-one, I constructed the
        set \(E_\eta\) of the points within \(\eta\) of \(A(B(0,1))\) with \(m(E_\eta)\lt \varepsilon\): the
        compact set \(A(\overline B(0,1))\) has measure 0, so the outer regularity of Lebesgue measure
        gives an open \(V\supset A(\overline B(0,1))\) with \(m(V)\lt \varepsilon\), and \(\eta\) can be the
        distance from \(A(\overline B(0,1))\) to the complement of \(V\). Then I proved
        \(m(E)\lt \varepsilon r^k\) by scaling \(E\) by \(1/r\) into \(E_\eta\). I also derived the estimate
        \(|F(x)-x|\lt \varepsilon|x|\) of the invertible case from the definition of the derivative.</p>

        <p><b>A monotone absolutely continuous substitution.</b> For
        \(\int_\alpha^\beta f(t)\,dt=\int_a^bf(\varphi(x))\varphi'(x)\,dx\), I checked every hypothesis of
        Theorem 7.26 for \(T=\varphi\) on \(X=V-Z-\Omega\), where \(Z\) is the null set on which
        \(\varphi'\) does not exist and \(\Omega\) the union of the segments on which \(\varphi\) is
        constant: \(X\) is measurable, \(\varphi\) is one-to-one and differentiable on \(X\), and
        \(m(\varphi(V-X))=0\), because an absolutely continuous function maps null sets to null sets (7.18)
        and \(\varphi(\Omega)\) is countable.</p>

        <p><b>Around these.</b> The steps of the proof of Lemma 7.23; why \(T(B(x,r))\) is
        \(\sigma\)-compact and so measurable; and the inclusions
        \(B(0,(1-\varepsilon)r)\subset F(B(0,r))\subset B(0,(1+\varepsilon)r)\) in the invertible
        case.</p>""",
        used=r"Brouwer's fixed point theorem, the outer regularity of Lebesgue measure (Theorem 2.17), the positive distance from a compact set to a disjoint closed set, the behaviour of Lebesgue measure under dilations, absolutely continuous functions mapping null sets to null sets (7.18).",
        notes_pages=4, notes_desc=NOTES_STD,
        ann_pages=3, ann_desc="Pages 151, 152 and 156 of Rudin, with my notes in the margins.",
    ),
    dict(
        anchor="differentiation-of-measures-and-ftc",  # link: left-to-the-reader.html#differentiation-of-measures-and-ftc
        slug="differentiation-of-measures-ftc", status="complete",
        title="Differentiation of Measures and the Fundamental Theorem of Calculus",
        short="Differentiation of measures and the FTC",
        field="Measure theory and real analysis",
        src=RUDIN + ", &sect;&sect;7.3&ndash;7.21 &middot; 2023",
        overview=r"""
        <p>Chapter 7 of Rudin's <i>Real and Complex Analysis</i> differentiates measures with respect to
        Lebesgue measure. The maximal function and its weak-type inequality (Theorem 7.4) lead to Lebesgue's
        differentiation theorem, to metric density (7.12), and to the easy half of the fundamental theorem
        of calculus. Then 7.16 asks when \(f(x)-f(a)=\int_a^xf'(t)\,dt\) holds, with a Cantor-type function
        for which it fails, and Theorem 7.21 proves it when \(f'\) exists at every point and is in \(L^1\).
        I filled in the steps of these arguments.</p>

        <p><b>Metric density.</b> I proved that no set \(E\subset\mathbb R^1\) satisfies
        \(\varepsilon\lt m(E\cap I)/m(I)\lt 1-\varepsilon\) for every segment \(I\): almost every point has
        metric density 0 or 1, and around such a point one of the two inequalities fails for small
        \(I\).</p>

        <p><b>The Cantor-type function.</b> I computed \(\int_Ig_{n+1}=2^{-n}\) on each interval \(I\) of
        \(E_n\), explained why \(f_{n+1}=f_n\) off \(E_n\), and found by cases that
        \(|f_n-f_{n+1}|\le2^{-n-1}\), which is sharper than the book's bound. I extended the book's
        estimate (7) to \(|f_n-f_{n+2}|\lt 3\cdot2^{-n}\), \(|f_n-f_{n+3}|\lt 3.5\cdot2^{-n}\), and so on, so
        that \((f_n)\) is uniformly Cauchy and converges uniformly to a nondecreasing \(f\).</p>

        <p><b>When the fundamental theorem of calculus holds.</b> I put together exactly when
        \(f(x)-f(a)=\int_a^xf'\) holds or fails: a continuous \(f'\) everywhere is enough; differentiability
        everywhere is not, and neither is differentiability almost everywhere with \(f'\in L^1\); and the
        formula holds exactly when \(f\) is absolutely continuous. In Theorem 7.21 I explained the choice of
        \(\delta_x\): \(\{g>f'(x)\}\) is open because \(g\) is lower semicontinuous, and the difference
        quotient stays below \(f'(x)+\eta\) near \(x\) because \(f'(x)\) exists.</p>

        <p><b>Around these.</b> Why the proof of Theorem 7.4 works as well for a \(\sigma\)-finite regular
        positive measure, and why the regularity of Lebesgue measure lets one take the supremum over compact
        sets; why the characteristic function of \(E\) may be used for metric density; and why
        \(m(E_n)=\delta_n\).</p>""",
        used=r"the covering lemma 7.3, lower semicontinuity of the maximal function, the regularity of Lebesgue measure (Theorem 2.18), Lebesgue points, uniformly Cauchy sequences, the Vitali&ndash;Carath&eacute;odory theorem (Theorem 2.25), absolute continuity.",
        notes_pages=4, notes_desc=NOTES_STD,
        ann_pages=5, ann_desc="Pages 137, 141, 144&ndash;145 and 149 of Rudin, with my notes in the margins.",
    ),
    dict(
        anchor="product-measures",  # link: left-to-the-reader.html#product-measures
        slug="product-measures", status="complete",
        title="Product Measures: Completion, Convolution and Distribution Functions",
        short="Product measures",
        field="Measure theory",
        src=RUDIN + ", Ch. 8, Thms. 8.11&ndash;8.18 &middot; 2025",
        overview=r"""
        <p>Chapter 8 of Rudin's <i>Real and Complex Analysis</i> builds product measures and proves
        Fubini's theorem. The product \(m_1\times m_1\) is not complete, and its completion is Lebesgue
        measure \(m_2\) (Theorem 8.11); Fubini's theorem survives the completion, with sections that are
        measurable only almost everywhere (Theorem 8.12). Two applications follow: the convolution of two
        \(L^1\) functions is in \(L^1\) (Theorem 8.14), and integrals of \(\varphi\circ f\) can be computed
        from the distribution function \(\mu\{f>t\}\) (Theorem 8.16), which gives the
        Hardy&ndash;Littlewood maximal theorem in \(L^p\) (Theorem 8.18). I filled in the steps that the book
        passes over.</p>

        <p><b>\(m_k\) is the completion of \(m_r\times m_s\).</b> I proved that \(E\times\mathbb R^s\) is
        Lebesgue measurable for every measurable \(E\subset\mathbb R^r\), by trapping it between an
        \(F_\sigma\) and a \(G_\delta\) set; that \(m_r\times m_s\) is translation invariant and agrees with
        \(m_k\) on \(k\)-cells; and that \(\mathfrak M_k\) adds only sets of measure zero to
        \(\mathfrak M_r\times\mathfrak M_s\).</p>

        <p><b>Fubini's theorem for completed products.</b> I explained why the section \(h_x\) is measurable
        for almost every \(x\) when \(h=0\) almost everywhere, and why the iterated and double integrals of
        \(f\) are those of an \(\mathscr S\times\mathscr T\)-measurable \(g\) equal to \(f\) almost
        everywhere, through simple functions.</p>

        <p><b>Convolution through measurable versions.</b> I followed the proof of Theorem 8.14 with
        Theorem 8.12: \(F(x,y)=f(x-y)g(y)\) has an \(\mathscr S\times\mathscr T\)-measurable version with
        the same double integral, the iterated integral is finite, so \(F\in L^1(\mathbb R^2)\), and
        \(h(x)=\int F_x\,dm\) is in \(L^1(\mathbb R^1)\) in the sense of measurable extensions.</p>

        <p><b>Distribution functions.</b> I proved that the set \(E=\{(x,t):f(x)>t\}\) in the proof of
        Theorem 8.16 is measurable, as a countable union of measurable rectangles built from the simple
        functions of Theorem 1.17, and that a distribution function, being monotonic, is Borel
        measurable.</p>

        <p><b>Around these.</b> Why \(\|Mf\|_\infty\le\|f\|_\infty\) (8.17); why the estimate (1) in the
        proof of Theorem 8.18 applies to \(g_t\); and the Borel versions of \(f\) and \(g\) in the proof of
        Theorem 8.14.</p>""",
        used=r"the completion of a measure (1.36), the \(F_\sigma\) and \(G_\delta\) description of Lebesgue measurable sets (2.20), translation-invariant measures on \(\mathbb R^k\) (2.20), Fubini's theorem (8.8), simple functions increasing to a measurable function (1.17), H&ouml;lder's inequality.",
        notes_pages=5, notes_desc=NOTES_STD,
        ann_pages=5, ann_desc="Pages 168&ndash;169 and 171&ndash;173 of Rudin, with my notes in the margins.",
    ),
    dict(
        anchor="fiber-bundles",  # link: left-to-the-reader.html#fiber-bundles
        slug="fiber-bundles", status="complete", corrects=True,
        title="Fiber Bundles: Charts, the Klein Bottle, Path Lifting and Contractible Bases",
        short="Fiber bundles",
        field="Differential geometry and topology (fiber bundles)",
        src=AMR + ", &sect;3.4, Thm. 3.4.30 and Supplement 3.4B &middot; 2025",
        overview=r"""
        <p>Section 3.4 of Abraham, Marsden and Ratiu defines locally trivial fiber bundles
        (Definition 3.4.27), gives a fiber bundle its manifold structure from bijective charts
        (Proposition 3.4.28), discusses examples including the Klein bottle (3.4.29), proves the path
        lifting theorem (Theorem 3.4.30), and shows in Supplement 3.4B that every fiber bundle over a
        contractible base is trivial (Theorem 3.4.35). I proved the steps that the book leaves out.</p>

        <p class="fix"><b>Correction to the book.</b> Theorem 3.4.30 says that the lift \(\tilde c\) of a
        path \(c\) with \(\tilde c(0)=c_0\) is unique. It is not, as soon as the typical fiber \(F\) has
        nonconstant paths: the proof builds the lift from pieces \(\tilde c_i(t)=\chi_i^{-1}(c(t),f_i)\) with
        each \(f_i\) constant, and replacing the \(f_i\) by paths \(f_i(t)\) in \(F\), chosen so that the
        pieces still join up, gives other lifts.</p>

        <p><b>The manifold structure.</b> I showed that each fiber \(E_b=\pi^{-1}(b)\) is closed, because
        points are closed in \(B\) and \(\pi\) is continuous; explained why the \(C^k\) structure that the
        fiber bundle charts give \(E\) is unique under condition (ii) of Proposition 3.4.28; and showed how
        charts of \(B\) and \(F\) give charts of \(E\).</p>

        <p><b>The Klein bottle.</b> I worked out what happens along its two coordinates: a full turn in
        \(b\) comes back to the same point, while a full turn in \(a\) sends \([a,b]\) to \([a,-b]\), a
        reflection of the fiber. This twist is the reason \(K\) is not the trivial bundle
        \(S^1\times S^1\) (Exercise 3.4-16).</p>

        <p><b>Path lifting and connectedness.</b> I explained how the intervals \([t_i,t_{i+1}]\) in the
        proof of Theorem 3.4.30 are chosen; why the case \(k=0\) of Corollary 3.4.31 needs pathwise
        connected \(B\) and \(F\); and why for \(k\ge1\) connectedness is enough: manifolds are locally
        pathwise connected, so connected ones are pathwise connected (Proposition 1.6.7).</p>

        <p><b>Bundles over contractible bases.</b> I followed Lemmas 3.4.32&ndash;3.4.34 and
        Theorem 3.4.35: how the trivializations are modified to agree on \(B\times\{0\}\); why \(E\) is
        isomorphic to the pull-back \(\chi^*(B\times\{0\}\times F)\), and so trivial; and why, for a
        contraction \(h\), the pull-back \(h^*E\) restricts to a trivial bundle over \(B\times\{0\}\) and to
        \(E\) over \(B\times\{1\}\).</p>

        <p><b>Around these.</b> The case \(k=0\) of Definition 3.4.27; the easy direction of
        Example 3.4.29(C), that a trivial vector bundle is a trivial fiber bundle; and why Lemma 3.4.32 is
        not a local statement.</p>""",
        used=r"continuous images of connected sets and local path-connectedness of manifolds (Propositions 1.6.4 and 1.6.7), fiber bundle maps and pull-back bundles (Exercise 3.4-15), homotopies and contractible spaces.",
        notes_pages=5, notes_desc=NOTES_STD,
        ann_pages=5, ann_desc="Pages 166&ndash;167 and 169&ndash;171 of Abraham&ndash;Marsden&ndash;Ratiu, with my notes in the margins.",
    ),
    dict(
        anchor="tensor-fields-as-multilinear-maps",  # link: left-to-the-reader.html#tensor-fields-as-multilinear-maps
        slug="tensor-fields-multilinear-maps", status="complete", corrects=True,
        title="Tensor Fields as Multilinear Maps, and Strong Riemannian Metrics",
        short="Tensor fields as multilinear maps",
        field="Differential geometry (tensor fields and Riemannian metrics)",
        src=AMR + ", &sect;6.2, Def. 6.2.12 and Prop. 6.2.20 &middot; 2026",
        overview=r"""
        <p>Section 6.2 of Abraham, Marsden and Ratiu defines tensor fields on a manifold as smooth sections
        of the tensor bundles, introduces weak and strong (pseudo-)Riemannian metrics (Definition 6.2.12),
        and in Proposition 6.2.20 identifies tensor fields with the maps on one-forms and vector fields that
        are multilinear over the ring \(\mathcal F(M)\) of smooth functions. I proved what the book states
        without proof, and found what Proposition 6.2.20 needs on a Banach manifold.</p>

        <p class="fix"><b>Correction to the book.</b> The proof of Proposition 6.2.20 uses that
        \(\ell(\alpha^1,\dots,X_s)(m)\) depends only on the values of the fields at \(m\). In finite
        dimensions this follows from \(\mathcal F(M)\)-linearity, because locally
        \(X=X^i\,\partial/\partial x^i\); for a manifold modelled on an infinite-dimensional Banach space the
        book's argument does not give it. So the isomorphism holds for the \(\mathcal F(M)\)-multilinear maps
        with this property, which in finite dimensions are all of them.</p>

        <p><b>Tensor fields are \(\mathcal F(M)\)-multilinear.</b> I showed both directions: a tensor field
        is multilinear over \(C^\infty(M)\), and a smooth map on \(T^*M\times\cdots\times TM\) that is
        multilinear over \(C^\infty(M)\) is a tensor field; and why \(t(\alpha^1,\dots,X_s)\) is smooth
        (Proposition 6.2.11), from the Leibniz rule.</p>

        <p><b>A strong Riemannian metric makes \(T_mM\) a Hilbert space.</b> The book remarks that a strong
        Riemannian manifold is modelled on a Hilbertizable space. I proved it: the norm
        \(|\!|\!|x|\!|\!|=\|g(m)(x,\cdot)\|\) is equivalent to the norm of \(T_mM\), because
        \(v\mapsto g(m)(v,\cdot)\) is an isomorphism of Banach spaces, and the inner product norm
        \(g(m)(x,x)^{1/2}\) is equivalent to \(|\!|\!|\cdot|\!|\!|\), by the Cauchy&ndash;Schwarz inequality
        and the continuity of \(g(m)\).</p>

        <p><b>Proposition 6.2.20 in my own way.</b> I built the tensor field \(t\) from \(\ell\) with a chart
        chosen at each point and fields that are constant in it near the point; showed that \(t(m)\) is
        well defined by a bump function argument, and that \(t\) is smooth by Proposition 3.4.3. I also
        worked out the \(C^k\) version, and why maps that are localizable do not need a smooth norm on the
        model space.</p>

        <p><b>Around these.</b> Why the matrices of a change of coordinates are invertible and unique, and
        why raising and lowering indices needs a strong metric.</p>""",
        used=r"dual norms and the equivalence of norms (2.1.9), the Banach isomorphism theorem, the Cauchy&ndash;Schwarz inequality, bump functions on a model space with a smooth norm, local vector bundle maps (Proposition 3.4.3).",
        notes_pages=5, notes_desc=NOTES_STD,
        ann_pages=4, ann_desc="Pages 352&ndash;353 and 357&ndash;358 of Abraham&ndash;Marsden&ndash;Ratiu, with my notes in the margins.",
    ),
    dict(
        anchor="manifolds-with-boundary-and-boundary-orientation",  # link: left-to-the-reader.html#manifolds-with-boundary-and-boundary-orientation
        slug="boundary-points-boundary-orientation", status="complete", corrects=True,
        title="Manifolds with Boundary and Stokes&rsquo; Theorem: Boundary Points and the Boundary Orientation",
        short="Boundary points and the boundary orientation",
        field="Differential geometry (manifolds with boundary)",
        src=AMR + ", &sect;8.2, Defs. 8.2.1&ndash;8.2.7 and Thm. 8.2.8 &middot; 2025",
        overview=r"""
        <p>Section 8.2 of Abraham, Marsden and Ratiu prepares and proves Stokes' theorem
        \(\int_{\partial M}\alpha=\int_Md\alpha\) (Theorem 8.2.8): half-spaces of a Banach space and smooth
        maps on them (Definitions 8.2.1 and 8.2.2), manifolds with boundary (Definition 8.2.5), and the
        orientation that the boundary inherits from \(M\) (Definition 8.2.7). I filled in the steps that the
        book leaves out, and corrected one of its remarks.</p>

        <p class="fix"><b>Correction to the book.</b> For an open set \(U\) of the half-space
        \(E_\lambda=\{\lambda\ge0\}\), the book defines \(\partial U=U\cap\ker\lambda\) and remarks that it is
        the topological boundary of \(U\) intersected with that of \(E_\lambda\). I computed that
        intersection: it is \(\operatorname{cl}(U)\cap\ker\lambda\), which can contain points that are not in
        \(U\). So the remark holds only when \(\operatorname{cl}(U)\cap\ker\lambda\subset U\).</p>

        <p><b>Smooth maps at boundary points.</b> I showed why the derivative of a smooth map at a boundary
        point does not depend on the extension used to define it, and filled in the isomorphism
        \(S_f(y,t)=y+tf\) of \(\ker\mu\oplus\mathbb R\) onto \(F\) in Lemma 8.2.3, and the sequence in
        Lemma 8.2.4.</p>

        <p><b>Manifolds with boundary.</b> I proved that \(\operatorname{cl}(\operatorname{Int}M)=M\), so
        that \(\partial M\) is the topological boundary of \(\operatorname{Int}M\), and that the tangent space
        at a boundary point is all of \(E\), not \(E_\lambda\) or \(\ker\lambda\).</p>

        <p><b>The boundary orientation and Stokes' theorem.</b> I showed that the boundary orientation does
        not depend on the chart or on the outward vector chosen; explained why the fundamental theorem of
        calculus is applied on each side of 0, and where the sign \((-1)^n\) comes from; and built the
        outward unit normal of Corollary 8.2.10 by Gram&ndash;Schmidt,
        \(v=-\partial_n-\sum g^{ij}g(-\partial_n,\partial_i)\,\partial_j\) and
        \(n=v/\sqrt{g(v,v)}\), which shows that it is smooth.</p>

        <p><b>Around these.</b> Why the model spaces of \(\operatorname{Int}M\) and \(\partial M\) are \(E\)
        and \(\ker\lambda\), so that \(\dim\partial M=n-1\) for any \(\lambda\); and why only one term of
        \(\alpha\) survives on \(\partial U\) in the proof of Stokes' theorem.</p>""",
        used=r"closures and boundaries in the relative topology, the Banach isomorphism theorem, the inverse function theorem, orientations of bases through wedge products, the fundamental theorem of calculus, the Gram&ndash;Schmidt process for a Riemannian metric.",
        notes_pages=5, notes_desc=NOTES_STD,
        ann_pages=5, ann_desc="Pages 458&ndash;460 and 463&ndash;464 of Abraham&ndash;Marsden&ndash;Ratiu, with my notes in the margins.",
    ),
    dict(
        anchor="baire-open-mapping-and-fourier-series",  # link: left-to-the-reader.html#baire-open-mapping-and-fourier-series
        slug="baire-open-mapping-fourier-divergence", status="complete",
        title="Baire&rsquo;s Theorem, the Open Mapping Theorem and Divergence of Fourier Series",
        short="Baire, open mapping and Fourier series",
        field="Functional analysis and Fourier analysis",
        src=RUDIN + ", Ch. 5, Thms. 5.6&ndash;5.14 &middot; 2022",
        overview=r"""
            <p>Chapter 5 of Rudin's <i>Real and Complex Analysis</i> derives from Baire's theorem (5.6) the
            Banach&ndash;Steinhaus theorem (5.8) and the open mapping theorem (5.9&ndash;5.10), and applies them:
            the Fourier series of the functions in a dense \(G_\delta\) subset of \(C(T)\) diverge on a dense
            \(G_\delta\) set of points (5.12), and no countable dense set is a \(G_\delta\) (5.13). I filled in the
            steps of these proofs, partly on handwritten pages.</p>

            <p><b>Baire's theorem.</b> I showed that a set is dense exactly when it has a point in every nonempty
            open set, and filled in the choice of the balls in the proof.</p>

            <p><b>Nowhere dense and somewhere dense sets.</b> I proved the basic facts about nowhere dense sets
            and their complements, derived the category theorem from Baire's theorem, and proved on two
            handwritten pages that a set is nowhere dense exactly when it is not somewhere dense, that is, when
            there is no nonempty open \(O\) with \(\operatorname{cl}(S\cap O)=\operatorname{cl}(O)\). The open
            mapping theorem uses this: some \(\Lambda(kU)\) is not nowhere dense, so its closure contains an open
            set.</p>

            <p><b>Banach&ndash;Steinhaus and the open mapping theorem.</b> I explained why
            \(\varphi(x)=\sup_\alpha\|\Lambda_\alpha x\|\) is lower semicontinuous, the series
            \(x=\sum x_n\) with \(\|x\|\lt 1+\epsilon\) that finishes the open mapping theorem, and the bound
            \(\|\Lambda^{-1}\|\le1/\delta\).</p>

            <p><b>Divergence of Fourier series.</b> To show that \(\|\Lambda_n\|=\|D_n\|_1\), I built continuous
            functions \(f_j\) with \(-1\le f_j\le1\) and \(f_j\to g\) almost everywhere, where \(g=\pm1\)
            according to the sign of \(D_n\), from the Fej&eacute;r means of \(g\); justified the dominated
            convergence step; and explained why the set where \(s^*(f;x)=\infty\) is a \(G_\delta\).</p>

            <p><b>Countable dense sets are not \(G_\delta\).</b> On a handwritten page I proved that a finite set
            is nowhere dense in a space without isolated points, so that the sets \(W_n\) in the proof of
            Theorem 5.13 are dense and open.</p>

            <p><b>Around these.</b> The Riemann&ndash;Lebesgue lemma (5.14).</p>""",
        used=r"Baire's theorem, lower semicontinuity of suprema of continuous functions, absolutely convergent series in Banach spaces, Fej&eacute;r means and their convergence, the dominated convergence theorem, the Dirichlet kernel.",
        notes_pages=5, notes_desc=NOTES_STD,
        ann_pages=9, ann_desc="Pages 97&ndash;100 and 102&ndash;103 of Rudin with my notes, and three handwritten pages: two on somewhere dense sets and one for Theorem 5.13.",
    ),
    dict(
        anchor="cauchy-theorem-local-and-global",  # link: left-to-the-reader.html#cauchy-theorem-local-and-global
        slug="cauchy-theorem-local-global", status="complete",
        title="Cauchy&rsquo;s Theorem, Local and Global",
        short="Cauchy&rsquo;s theorem, local and global",
        field="Complex analysis",
        src=RUDIN + ", Thms. 10.12&ndash;10.16, 10.35, 10.37 and 10.40 &middot; 2023",
        overview=r"""
            <p>Chapter 10 of Rudin's <i>Real and Complex Analysis</i> proves Cauchy's theorem first locally, for
            a triangle by Goursat's subdivision (Theorem 10.13) and then in a convex set (10.14&ndash;10.15), and
            then globally: if a cycle \(\Gamma\) in \(\Omega\) winds zero times around every point outside
            \(\Omega\), then \(\int_\Gamma f=0\) for every \(f\in H(\Omega)\) (Theorem 10.35, proved with
            Liouville's theorem). It also shows how the index jumps across a path (10.37) and that it does not
            change under homotopy (10.40). I filled in the steps of these proofs.</p>

            <p><b>Path integrals.</b> I explained why \(\int_\gamma f(z)\,dz\) is a Riemann integral that equals
            the Lebesgue integral, so that the properties of both can be used.</p>

            <p><b>Cauchy's theorem for a triangle.</b> I proved that the nested triangles
            \(\Delta\supset\Delta_1\supset\Delta_2\supset\cdots\) have exactly one common point \(z_0\); explained
            why the integral of the linear part \(f(z_0)+f'(z_0)(z-z_0)\) vanishes, as the derivative of an entire
            function; and how the exceptional point \(p\) is handled.</p>

            <p><b>The global Cauchy theorem.</b> I filled in the continuity of
            \(h(z)=\frac1{2\pi i}\int_\Gamma g(z,w)\,dw\) by uniform continuity, the removable singularity of
            \(g(\cdot,w)\), the holomorphy of \(h_1\), and why the entire function \(\varphi\) is bounded, so that
            Liouville's theorem applies.</p>

            <p><b>The index jump.</b> In Theorem 10.37 I explained the paths \(C\), \(f\), \(g\) and \(h\) and the
            regions they bound, and why the disc \(D(2a-\zeta;2r)\) contains the closed disc
            \(\overline D(a;r)\) except the point \(\zeta\), which gives \(\operatorname{Ind}_g(a-bi)=0\).</p>

            <p><b>Homotopy.</b> I showed that \(\Omega\)-homotopic curves lie in one component of \(\Omega\);
            explained the polygonal paths \(\gamma_k\) and the inequality \(|\alpha-\gamma_k(s)|>\epsilon\) in the
            proof of Theorem 10.40; and showed that its condition \(\alpha\notin\Omega\) can be relaxed to
            \(\alpha\notin H(I^2)\), by replacing \(\Omega\) with \(\Omega-\{\alpha\}\).</p>

            <p><b>Around these.</b> Why \(\int_\gamma z^n\,dz=0\) needs \(0\notin\gamma^*\) for negative \(n\);
            Theorems 10.14 and 10.15; and why the inequality in Lemma 10.39 must be strict.</p>""",
        used=r"Riemann and Lebesgue integrals, nested compact sets, uniform continuity on compact sets, Morera's theorem, removable singularities (Theorem 10.20), Liouville's theorem, the index on the components of the complement of a path (Theorem 10.10), connectedness of open sets in the plane.",
        notes_pages=5, notes_desc=NOTES_STD,
        ann_pages=10, ann_desc="Pages 201, 205&ndash;207 and 218&ndash;223 of Rudin, with my notes in the margins.",
    ),
    dict(
        anchor="volume-forms-and-haar-measure",  # link: left-to-the-reader.html#volume-forms-and-haar-measure
        slug="volume-forms-haar-measure", status="complete", corrects=True,
        title=r"Volume Forms and Haar Measure: the Lemma \(i_X\mu=*X^\flat\) and the Modular Function",
        short="Volume forms and Haar measure",
        field="Differential geometry and Lie groups",
        src=AMR + ", &sect;7.5, Lemma 7.5.22 and Props. 7.5.23 and 7.5.25 &middot; 2026",
        overview=r"""
            <p>The end of Section 7.5 of Abraham, Marsden and Ratiu treats the volume form and the
            \(\alpha\)-densities of a pseudo-Riemannian manifold, the Hodge star and the codifferential, the lemma
            \(i_X\mu=*X^\flat\) (7.5.22) that gives the divergence formula \(\operatorname{div}X=-\delta X^\flat\)
            (7.5.23), and Haar measure on Lie groups (7.5.25). I proved the lemma in full and worked out the
            modular function.</p>

            <p class="fix"><b>Corrections to the book.</b> In the proof of Lemma 7.5.22 the book writes
            \(\sqrt{g(X(x),X(x))}\); for an indefinite metric it must be \(\sqrt{|g(X(x),X(x))|}\).
            Proposition 7.5.25 needs \(G\) connected as well as compact: in general
            \(R_g^*\mu=c(g)\mu\) with \(c(g)=\det(\operatorname{Ad}_{g^{-1}})\), and connectedness makes
            \(c(g)\) positive, so that \(R_g\) preserves orientation and integration gives \(c(g)=1\).</p>

            <p><b>The lemma \(i_X\mu=*X^\flat\).</b> The book's proof uses an orthonormal basis adapted to
            \(X(x)\), which does not exist when \(X(x)\) is a null vector. I proved the lemma in two separate
            ways: for \(g(X(x),X(x))\ne0\) with such a basis, and for null \(X(x)\) by a permutation computation
            in an arbitrary orthonormal basis. I also showed why equality on \((v_2,\dots,v_n)\) gives equality
            on all inputs.</p>

            <p><b>The divergence formula.</b> I wrote out the steps of Proposition 7.5.23: Cartan's formula and
            \(d\mu=0\) give \(L_X\mu=d\,i_X\mu=d*X^\flat\), and \(*\) acts on the function \(\delta X^\flat\)
            pointwise.</p>

            <p><b>Haar measure and the modular function.</b> I proved that the left-invariant volume form is
            unique up to a constant, and that its right translates are again left invariant, so that
            \(R_g^*\mu=c(g)\mu\); and I computed \(c(g)=\det(\operatorname{Ad}_{g^{-1}})\) from
            \(T_eR_g=T_eL_g\circ\operatorname{Ad}_{g^{-1}}\). For \(G\) compact and connected, \(c(g)>0\), and
            integration over \(G\) gives \(c=1\), so \(\mu\) is right invariant.</p>

            <p><b>Around these.</b> Why the \(\alpha\)-density is unique, and smooth on any \(M\), orientable or
            not; and the invariance of integrals under translations.</p>""",
        used=r"orthonormal bases for indefinite metrics, antisymmetrization and the wedge product (Proposition 7.2.10), the Hodge star on a basis (7.2.6), permutations and their signs, Cartan's formula, the adjoint representation, the change of variables formula (8.1.7), connectedness.",
        notes_pages=4, notes_desc=NOTES_STD,
        ann_pages=3, ann_desc="Pages 441&ndash;443 of Abraham&ndash;Marsden&ndash;Ratiu, with my notes in the margins.",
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

    <p><b>In each entry, the first document sets out my work in an organized, typeset form; the second
    is the original, the book&rsquo;s own pages, where I did that work in text boxes and, at times, on
    handwritten pages.</b></p>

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
