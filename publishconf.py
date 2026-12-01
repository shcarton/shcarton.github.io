"""Pelican settings for the published site (used by the GitHub Actions deploy)."""

import os
import sys

sys.path.append(os.curdir)
from pelicanconf import *  # noqa: E402,F401,F403

SITEURL = "https://shcarton.github.io"
RELATIVE_URLS = False
DELETE_OUTPUT_DIRECTORY = True
