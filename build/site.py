#!/usr/bin/env python3
"""Fill the website with the released parts.

    python3 build/site.py

For each part that has a designed PDF in build/, this renders every page to an
image for the 3D reader (site/pages/<n>/001.webp ...), copies the PDF and EPUB
to site/downloads/, and writes site/parts.json, which the page reads.
The page images and downloads are build outputs and are not committed.
"""
import glob, json, os, re, shutil, subprocess, tempfile
from partcolours import COLOURS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
DOWNLOADS = os.path.join(ROOT, "build", "downloads")   # uploaded to the release below by deploy.sh
RELEASE_URL = "https://github.com/cameronsevern/the-human-empire/releases/download/downloads"
DPI = 170          # A5 at 170 dpi is about 990 x 1405 pixels: sharp when a page fills the screen

RELEASED = {1, 2, 3, 4, 5, 6, 7, 8}    # parts that are public on the site; add a number here when a part is ready

PARTS = [
    (1, "I", "Origins", (1, 7)),
    (2, "II", "Conquest", (8, 22)),
    (3, "III", "Faith", (23, 39)),
    (4, "IV", "Expansion", (40, 51)),
    (5, "V", "Wealth", (52, 70)),
    (6, "VI", "War", (71, 83)),
    (7, "VII", "Dominion", (84, 109)),
    (8, "VIII", "A New Empire", (110, 115)),
]


def chapters(first, last, pdf):
    """Chapter titles with the PDF page each one starts on, for the reader's contents list."""
    out = []
    text = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout.split("\f")
    for n in range(first, last + 1):
        folder = glob.glob(os.path.join(ROOT, "chapters", f"{n:02d}-*"))[0]
        title = re.sub(r"^# \d+\.\s*", "", open(os.path.join(folder, "chapter.md")).readline().strip())
        lede = open(os.path.join(folder, "chapter.md")).read().split("\n\n")[2].strip()[:40]
        # the PDF sets straight quotes as curly ones, so both sides are compared with quotes straightened
        flat = lambda t: re.sub(r"\s+", " ", t).translate(str.maketrans("\u2018\u2019\u201c\u201d", "''\"\""))
        key = flat(lede)
        page = next((i + 1 for i, t in enumerate(text) if i > 2 and key[:25] in flat(t)), None)
        out.append({"n": n, "title": title, "page": page})
    return out


data = []
for n, roman, title, span in PARTS:
    entry = {"n": n, "roman": roman, "title": title, "released": False, "colour": COLOURS[roman]}
    shutil.rmtree(os.path.join(SITE, "pages", str(n)), ignore_errors=True)
    for ext in ("pdf", "epub"):
        for folder in (os.path.join(SITE, "downloads"), DOWNLOADS):  # site/downloads is the old place
            old = os.path.join(folder, f"the-human-empire-part-{n}.{ext}")
            if os.path.exists(old):
                os.remove(old)
    if span and n in RELEASED:
        stem = f"the-human-empire-ch{span[0]:02d}-{span[1]:02d}"
        pdf = os.path.join(ROOT, "build", stem + "-designed.pdf")
        epub = os.path.join(ROOT, "build", stem + ".epub")
        if os.path.exists(pdf):
            pages_dir = os.path.join(SITE, "pages", str(n))
            shutil.rmtree(pages_dir, ignore_errors=True)
            os.makedirs(pages_dir)
            with tempfile.TemporaryDirectory() as tmp:
                # drawn once at twice the size: that is the sharp copy the reader fetches when zoomed, and halved it is the ordinary one
                os.makedirs(os.path.join(pages_dir, "hi"))
                # the -sharp copy of the PDF has the same pages with larger pictures in them (see SUFFIX in build/pdf.py)
                sharp = pdf[:-4] + "-sharp.pdf"
                source = sharp if os.path.exists(sharp) and os.path.getmtime(sharp) >= os.path.getmtime(pdf) else pdf
                subprocess.run(["pdftoppm", "-r", str(2 * DPI), "-png", source, os.path.join(tmp, "p")], check=True)
                shots = sorted(glob.glob(os.path.join(tmp, "p-*.png")))
                for i, shot in enumerate(shots, start=1):
                    # the sharp copy is AVIF, about a third the size of WebP for the same look; the ordinary copy stays WebP,
                    # which every browser reads, so a browser without AVIF still shows the book and only loses the zoom detail
                    subprocess.run(["avifenc", "-q", "45", "-s", "6", "-j", "all", shot, os.path.join(pages_dir, "hi", f"{i:03d}.avif")],
                                   check=True, stdout=subprocess.DEVNULL)
                    subprocess.run(["magick", shot, "-resize", "50%", "-quality", "72", "-define", "webp:method=6",
                                    os.path.join(pages_dir, f"{i:03d}.webp")], check=True)
            # the PDF and EPUB are not part of the site: deploy.sh uploads them to a GitHub release, which has no size cap
            os.makedirs(DOWNLOADS, exist_ok=True)
            name = f"the-human-empire-part-{n}"
            shutil.copy(pdf, os.path.join(DOWNLOADS, name + ".pdf"))
            # v changes whenever the PDF does, so browsers never mix cached pages of an older build with new ones
            v = int(os.path.getmtime(pdf))
            entry.update(released=True, hi=True, v=v, pages=len(shots), pdf=f"{RELEASE_URL}/{name}.pdf",
                         chapters=chapters(span[0], span[1], pdf))
            if os.path.exists(epub):
                shutil.copy(epub, os.path.join(DOWNLOADS, name + ".epub"))
                entry["epub"] = f"{RELEASE_URL}/{name}.epub"
            size = sum(os.path.getsize(f) for f in glob.glob(os.path.join(pages_dir, "**", "*.*"), recursive=True)) / 1e6
            print(f"Part {roman}: {len(shots)} pages, {size:.0f} MB of page images")
    data.append(entry)

json.dump(data, open(os.path.join(SITE, "parts.json"), "w"), indent=1)
print("wrote", os.path.join(SITE, "parts.json"))
