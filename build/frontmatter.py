"""Shared opening pages for the print and electronic editions."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def opening_pages(first):
    if first == 1:
        plan = (ROOT / "the_human_empire.md").read_text()
        yield "preface", "Preface", plan.split("## Preface\n", 1)[1].split("\n## ", 1)[0].strip()
    introductions = {84: ("guide", "part-vii.md"), 110: ("introduction", "part-viii.md")}
    if first in introductions:
        slug, filename = introductions[first]
        heading, body = (ROOT / filename).read_text().split("\n", 1)
        yield slug, heading.removeprefix("# "), body.strip()
