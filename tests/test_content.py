"""Guards for the content files, so an edit cannot quietly break the site."""

from pathlib import Path

from portfolio.data.profile import PROFILE, SOCIAL_LINKS
from portfolio.data.projects import PROJECTS
from portfolio.data.research import PUBLICATIONS

ASSETS = Path(__file__).resolve().parent.parent / "assets"


def test_project_slugs_are_unique_and_url_safe():
    slugs = [p.slug for p in PROJECTS]
    assert len(slugs) == len(set(slugs))
    assert all(s == s.lower() and s.replace("-", "").isalnum() for s in slugs)


def test_links_are_https_or_absent():
    urls = [link.url for link in SOCIAL_LINKS]
    urls += [u for p in PROJECTS for u in (p.repo_url, p.demo_url) if u]
    urls += [u for p in PUBLICATIONS for u in (p.url, p.award_url, p.pdf_url) if u]
    assert all(u.startswith("https://") for u in urls)


def test_referenced_files_exist():
    paths = [PROFILE.photo, PROFILE.cv_path, "/images/og-image.png", "/styles/theme.css"]
    paths += [p.image for p in PROJECTS if p.image]
    for path in filter(None, paths):
        assert (ASSETS / path.lstrip("/")).is_file(), path


def test_cv_is_a_pdf():
    assert (ASSETS / PROFILE.cv_path.lstrip("/")).read_bytes().startswith(b"%PDF")
