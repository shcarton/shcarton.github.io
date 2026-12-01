"""Pelican settings for local development (`pelican --listen --autoreload`)."""

import datetime

AUTHOR = "Samuel Carton"
SITENAME = "Samuel Carton"
SITEURL = ""
SITE_DESCRIPTION = "Assistant professor of computer science at University of New Hampshire."
TIMEZONE = "America/New_York"
DEFAULT_LANG = "en"
CURRENT_YEAR = datetime.date.today().year  # footer copyright

PATH = "content"
THEME = "theme"
RELATIVE_URLS = True

# Social links shown at the bottom of the front page.
EMAIL = "samuel DOT carton AT unh.edu"
SCHOLAR_USERID = "Zx7iVcUAAAAJ"
LINKEDIN_USERNAME = "samuel-carton-b64b0b90"

# Navbar entries after "about": (title, url relative to the site root).
MENUITEMS = [
    ("publications", "publications/"),
    ("teaching", "teaching/"),
]

# Publications (see plugins/publications.py).
PLUGIN_PATHS = ["plugins"]
PLUGINS = ["publications"]
PUBLICATIONS_BIB = "papers.bib"  # relative to content/
PUBLICATIONS_PDF_DIR = "assets/pdf"  # relative to content/
MAX_AUTHOR_LIMIT = 3  # more authors are revealed on click

# This site is pages only: /<slug>/ URLs, no blog, feeds or archives.
PAGE_PATHS = ["pages"]
ARTICLE_PATHS = []
PAGE_URL = "{slug}/"
PAGE_SAVE_AS = "{slug}/index.html"
DIRECT_TEMPLATES = []
ARCHIVES_SAVE_AS = AUTHORS_SAVE_AS = CATEGORIES_SAVE_AS = TAGS_SAVE_AS = ""
AUTHOR_SAVE_AS = CATEGORY_SAVE_AS = TAG_SAVE_AS = ""
FEED_ALL_ATOM = FEED_ALL_RSS = CATEGORY_FEED_ATOM = TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = AUTHOR_FEED_RSS = None

# Files copied as-is. content/assets/... is served at /assets/... so lecture
# slides, datasets, PDFs and images keep their old URLs.
STATIC_PATHS = ["assets", "extra"]
EXTRA_PATH_METADATA = {
    "extra/robots.txt": {"path": "robots.txt"},
    "extra/.nojekyll": {"path": ".nojekyll"},
}
IGNORE_FILES = [".#*", "papers.bib"]

MARKDOWN = {
    "extension_configs": {
        "markdown.extensions.meta": {},
        "markdown.extensions.tables": {},
        "markdown.extensions.fenced_code": {},
        "markdown.extensions.attr_list": {},
        "markdown.extensions.md_in_html": {},
        "markdown.extensions.sane_lists": {},
    },
    "output_format": "html5",
}
