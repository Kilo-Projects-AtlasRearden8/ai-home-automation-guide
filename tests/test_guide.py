import re
import pathlib

import pytest

from .conftest import ROOT, DOCS, SITE, read

DOC_FILES = ["getting-started.md", "routines.md", "privacy.md"]
SITE_FILES = ["index.html", "routines.html", "privacy.html"]


@pytest.mark.parametrize("name", DOC_FILES)
def test_doc_exists(name):
    assert (DOCS / name).is_file(), f"Missing doc: {name}"


@pytest.mark.parametrize("name", SITE_FILES)
def test_site_file_exists(name):
    assert (SITE / name).is_file(), f"Missing site file: {name}"


def test_docs_combined_word_count():
    total = 0
    for name in DOC_FILES:
        text = read(DOCS / name)
        words = re.findall(r"\S+", text)
        total += len(words)
    assert total >= 3000, f"Docs have only {total} words, need 3000+"


def test_no_todos_or_stubs():
    patterns = ["TODO", "FIXME", "XXX", "placeholder", "Lorem ipsum", "TBD"]
    for path in list(DOCS.glob("*.md")) + list(SITE.glob("*.html")):
        text = read(path)
        for pat in patterns:
            assert pat.lower() not in text.lower(), f"Found '{pat}' in {path.name}"


def test_readme_has_usage_section():
    text = read(ROOT / "README.md")
    assert "## Usage" in text, "README missing Usage section"
    assert "python3 -m pytest" in text, "README missing test command"


def test_license_copyright_line():
    text = read(ROOT / "LICENSE")
    assert "Copyright (c) 2026 Asdale Dynamics, LLC" in text, "LICENSE copyright line wrong"


def test_readme_credits_asdale():
    text = read(ROOT / "README.md")
    assert "Asdale Dynamics, LLC" in text, "README missing Asdale Dynamics credit"


def test_site_internal_links_work():
    for name in SITE_FILES:
        text = read(SITE / name)
        for href in re.findall(r'href="([^"]+\.html)"', text):
            target = SITE / href
            assert target.is_file(), f"Broken link in {name}: {href}"


def test_docs_internal_links_work():
    for name in DOC_FILES:
        text = read(DOCS / name)
        for link in re.findall(r'\]\(([^)]+\.md)\)', text):
            target = DOCS / link
            assert target.is_file(), f"Broken link in {name}: {link}"


def test_idea_verdict_build():
    text = read(ROOT / "idea.md")
    assert "VERDICT: BUILD" in text, "idea.md must contain VERDICT: BUILD"


def test_status_md_exists():
    assert (ROOT / "STATUS.md").is_file(), "STATUS.md missing"


def test_no_github_workflows():
    assert not (ROOT / ".github" / "workflows").exists(), ".github/workflows must not exist"
