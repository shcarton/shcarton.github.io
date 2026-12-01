# shcarton.github.io

Samuel Carton's academic homepage, a static site built with [Pelican](https://getpelican.com/).
The look is carried over from the [al-folio](https://github.com/alshedivat/al-folio) Jekyll theme the site used to run on.

## Previewing locally

```bash
conda activate /data/anaconda3/envs/sam_website   # or: pip install -r requirements.txt
pelican --autoreload --listen                            # http://127.0.0.1:8000, rebuilds on save
```

## Publishing

Push to `master`. `.github/workflows/deploy.yml` builds the site with
`pelican content -s publishconf.py -o output` and publishes `./output` to the
`gh-pages` branch, which GitHub Pages serves.

## Editing content

| What | Where |
|---|---|
| Front page text | `content/pages/about.md` |
| Teaching list | `content/pages/teaching.md` (link a course with `[text]({filename}<slug>.md)`) |
| Syllabus pages | `content/pages/<slug>.md`, served at `/<slug>/` |
| Publications | `content/papers.bib` (a Zotero BibTeX export), rendered newest first by `plugins/publications.py`. If a PDF with the same name as the Zotero attachment is in `content/assets/pdf/`, a PDF button is shown. |
| Name, email, social links, navbar | `pelicanconf.py` |
| Page layouts | `theme/templates/` |
| Styles | `content/assets/css/main.css` (compiled al-folio theme) and `content/assets/css/custom.css` |
| Lecture slides, datasets, images | `content/assets/`, served at `/assets/...` |

Each page starts with a few metadata lines, e.g.

```
Title: CS759/859 Spring 2026
Slug: cs759spring2026
Description: CS759/859 - Natural Language Processing
Status: hidden
```

`Status: hidden` keeps a page out of Pelican's page list; it is still built
and reachable at its URL. The navbar is set by `MENUITEMS` in `pelicanconf.py`.
