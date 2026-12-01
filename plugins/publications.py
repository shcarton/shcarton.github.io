"""Pelican plugin: parse the BibTeX file into a `publications` template variable.

`publications` is a list of (year, [entry, ...]) pairs, newest year first, and
within a year newest month first. Settings (in pelicanconf.py), both relative
to the content directory:

    PUBLICATIONS_BIB      BibTeX file (a Zotero export)
    PUBLICATIONS_PDF_DIR  folder of PDFs; an entry gets a PDF link when its
                          Zotero attachment (or `pdf` field) names a file there
"""

import datetime
import re
from pathlib import Path

import bibtexparser
from bibtexparser.bparser import BibTexParser
from pelican import signals

SELF_FIRST, SELF_LAST = "Samuel", "Carton"
MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}


def _clean_latex(s):
    """Strip the BibTeX braces/escapes Zotero exports (e.g. {Analysis}, \\&)."""
    s = re.sub(r"\\([&%$#_])", r"\1", s)
    s = s.replace("{", "").replace("}", "").replace("--", "–")
    return re.sub(r"\s+", " ", s).strip()


def _parse_authors(field):
    authors = []
    for raw in re.split(r"\s+and\s+", field):
        raw = _clean_latex(raw)
        if "," in raw:
            last, first = [p.strip() for p in raw.split(",", 1)]
        else:
            parts = raw.rsplit(" ", 1)
            first, last = (parts[0], parts[1]) if len(parts) == 2 else ("", parts[0])
        authors.append({
            "name": f"{first} {last}".strip(),
            "is_self": last == SELF_LAST and first.startswith(SELF_FIRST[0]),
        })
    return authors


def _month_num(value):
    value = (value or "").strip().lower()
    if value.isdigit():
        return int(value)
    return MONTHS.get(value[:3], 0)


def _local_pdf(entry, pdf_dir):
    """Zotero's `file` field looks like "Name.pdf:C\\:\\path\\Name.pdf:application/pdf;..."."""
    candidates = []
    if entry.get("pdf"):
        candidates.append(entry["pdf"].split(":")[0])
    for attachment in entry.get("file", "").split(";"):
        candidates.append(attachment.split(":")[0].strip())
        candidates.append(re.split(r"[\\/]", attachment.rsplit(":", 1)[0])[-1])
    for name in candidates:
        if name.lower().endswith(".pdf") and (pdf_dir / name).is_file():
            return name
    return None


def load_publications(bib_path, pdf_dir):
    parser = BibTexParser(common_strings=True, ignore_nonstandard_types=False)
    with open(bib_path, encoding="utf-8") as f:
        db = bibtexparser.load(f, parser=parser)

    pubs = []
    for e in db.entries:
        etype = e.get("ENTRYTYPE", "").lower()
        if etype == "article":
            venue = e.get("journal", "")
        elif etype in ("inproceedings", "incollection"):
            venue = "In " + e["booktitle"] if e.get("booktitle") else ""
        else:
            venue = e.get("publisher", "") or e.get("note", "")
        month = _month_num(e.get("month"))
        pubs.append({
            "key": e["ID"],
            "title": _clean_latex(e.get("title", "")),
            "authors": _parse_authors(e.get("author", "")),
            "venue": _clean_latex(venue),
            "year": int(re.sub(r"\D", "", e.get("year", "0")) or 0),
            "month": month,
            "month_name": datetime.date(2000, month, 1).strftime("%b") if month else "",
            "abstract": _clean_latex(e.get("abstract", "")),
            "url": e.get("url") or (f"https://doi.org/{e['doi']}" if e.get("doi") else None),
            "pdf": _local_pdf(e, pdf_dir),
        })

    # Most recent first; entries with no month sort last within their year.
    pubs.sort(key=lambda p: (-p["year"], -p["month"], p["title"].lower()))

    by_year = {}
    for p in pubs:
        by_year.setdefault(p["year"], []).append(p)
    return list(by_year.items())


def add_publications(generator):
    settings = generator.settings
    content = Path(settings["PATH"])
    generator.context["publications"] = load_publications(
        content / settings.get("PUBLICATIONS_BIB", "papers.bib"),
        content / settings.get("PUBLICATIONS_PDF_DIR", "assets/pdf"),
    )


def register():
    signals.generator_init.connect(add_publications)
