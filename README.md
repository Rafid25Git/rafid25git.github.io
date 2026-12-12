# rafid25git.github.io

Personal academic website of Rafid Bin Azad. Plain HTML and CSS, no build tools needed on GitHub.

## Pages
- `index.html`: About
- `left-to-the-reader.html`: Left to the Reader (Math), proofs from books that I completed (or attempted), each with notes and annotated pages
- `left-to-the-reader-physics.html`: Left to the Reader (Physics), the mathematics behind arguments in physics books, laid out the same way
- `old-problems.html`: Old Problems
- `old-notes.html`: Old Notes (PDFs and covers in `pdfs/`)
- `youtube-videos.html`: YouTube Videos, each with a "My notes for this video" menu for its OneNote PDFs

The Research page is removed for now; `build.py` says how to restore it.

## Editing
Every page shares one masthead, so the simplest way to edit is `build.py`:
change the text in it, run `python3 build.py .` in this folder, and commit the regenerated `.html` files.
Small fixes can also be made directly in the `.html` files on GitHub.

- **Add an entry to Left to the Reader:** put the two PDFs and their cover images in `pdfs/`
  (`<slug>-notes.pdf`, `<slug>-annotated.pdf`, and a `.jpg` of each first page), add a `dict(...)` for it to
  `ENTRIES` in `build.py` (title, source, status `complete` or `attempt`, overview, page counts, card
  descriptions, and `anchor`, the entry's link name), then run `python3 build.py .`. Entries appear in the
  order of `ENTRIES`. For the Physics page, add the dict to `PHYSICS_ENTRIES` instead. Optional keys:
  `corrects=True` adds the "Corrects the book" chip (put the correction in a `<p class="fix">` paragraph of the
  overview), `used="..."` adds a "Mathematics I used" line, and `links=[(label, url)]` adds outside links.
- **Links to entries:** each entry has its own address, for example
  `https://rafid25git.github.io/left-to-the-reader.html#measure-and-volume-integral`, which opens that entry
  directly. The page shows it in each entry with a "Copy link" button. The links work once the site is public.
- **Add a problem to Old Problems:** copy the `<details class="note">` template in `build.py`
  (section "Old Problems"). Inline maths `\( ... \)`, display maths `$$ ... $$`. Remove the
  `<div class="empty">` line once the page has a problem.
- **PDF reader:** "Read here" opens a PDF full-size inside the page (`assets/reader.js`, drawn with PDF.js in
  `assets/pdfjs/`); "New tab" and "Download" are plain links. Opened from a downloaded folder (file://), the
  reader falls back to the browser's own PDF viewer.
- **Add notes to a video:** put `<slug>.pdf` and a cover `<slug>.jpg` in `pdfs/`, then add
  `dict(slug=..., title=..., pages=..., desc=...)` to that video's `notes` list in the "YouTube Videos"
  section of `build.py` and rebuild. To add a video, add a dict to `VIDEOS` with its YouTube id.
- **Add old notes:** put `<slug>.pdf` and a cover `<slug>.jpg` in `pdfs/`, then add another `_old_note(...)`
  block in the "Old Notes" section of `build.py` and rebuild.
- **Add a photo:** upload it as `assets/pfp.jpg`, then set `HAS_PHOTO = True` in `build.py` and rebuild.
- **Email:** `EMAIL` in `build.py` sets the email shown on About and in the footer.
- **Footer icons:** `SOCIAL` in `build.py` lists the footer links (Email, YouTube, Facebook). The YouTube and
  Facebook icons are Simple Icons glyphs (CC0) loaded from jsDelivr by the `.brand-*` rules in `style.css`.

## Hosting
GitHub Pages serves the site from the `main` branch, `/ (root)` folder (Settings → Pages).
A commit to `main` updates https://rafid25git.github.io within a minute or two.
