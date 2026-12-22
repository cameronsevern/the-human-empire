# The Human Empire

A history of humanity told through the rise and fall of empires.

Read the [115 chapters in order](contents.md), the [preface and original plan](the_human_empire.md), the [guide to Part VII](part-vii.md) and the [style sheet](style.md).

## Building a part

Run both commands from the repository root, in order, so the EPUB can use the PDF cover. Use the ranges and titles in [the site builder](build/site.py). Part I includes the preface, Part VII the reading guide and Part VIII [an introduction](part-viii.md).

    uv run --with typst python build/pdf.py 110 115 "Part VIII: A New Empire"
    uv run --with markdown python build/epub.py 110 115 "Part VIII: A New Empire"

## Website

`site/` is a static page: eight books on a desk, and a 3D reader that opens the parts that are out.

    python3 build/site.py                         # page images, downloads and parts.json from the PDFs in build/
    python3 -m http.server 4173 --directory site  # then open http://localhost:4173

The page images, downloads and `parts.json` are build outputs and are not committed. To release a part, add its
chapter range to `PARTS` and its number to `RELEASED` in `build/site.py`, run the script again, then `build/deploy.sh` to publish. `?slow=4` on the address slows the animations.
