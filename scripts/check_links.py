"""Request every external link in the content data and report its status.

    python scripts/check_links.py

Some sites (LinkedIn, ResearchGate) refuse automated requests; open those by hand.
"""

import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from portfolio.data.profile import SOCIAL_LINKS  # noqa: E402
from portfolio.data.projects import PROJECTS  # noqa: E402
from portfolio.data.research import PUBLICATIONS  # noqa: E402


def links() -> list[str]:
    urls = [link.url for link in SOCIAL_LINKS]
    for project in PROJECTS:
        urls += [project.repo_url, project.demo_url]
    for publication in PUBLICATIONS:
        urls += [publication.url, publication.award_url, publication.pdf_url]
    return list(dict.fromkeys(url for url in urls if url))


def status(url: str) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 link-check"})
    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            return str(response.status)
    except urllib.error.HTTPError as error:
        return str(error.code)
    except Exception as error:  # report every failure, never stop early
        return type(error).__name__


if __name__ == "__main__":
    for url in links():
        print(f"{status(url):>12}  {url}")
