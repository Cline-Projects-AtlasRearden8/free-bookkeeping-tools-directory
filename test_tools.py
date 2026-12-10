"""Automated tests for the Free Bookkeeping Tools Directory.

Verifies that all markdown docs exist, have real content (no placeholders),
and that the static HTML site builds correctly.
"""

import pathlib

REPO = pathlib.Path(__file__).parent


def test_readme_exists():
    """README.md must exist with a Usage section."""
    readme = REPO / "README.md"
    assert readme.exists(), "README.md must exist"
    content = readme.read_text()
    assert "Usage" in content, "README.md must have a Usage section"
    assert "copy-paste" in content.lower() or "command" in content.lower(), \
        "README.md Usage section must include copy-paste commands"


def test_license_exists():
    """LICENSE file must exist with correct copyright."""
    license_file = REPO / "LICENSE"
    assert license_file.exists(), "LICENSE file must exist"
    content = license_file.read_text()
    assert "Asdale Dynamics, LLC" in content, "LICENSE must credit Asdale Dynamics, LLC"
    assert "Copyright (c) 2026 Asdale Dynamics, LLC" in content, \
        "LICENSE must have exact copyright line"


def test_idea_md_exists():
    """idea.md must exist with VERDICT: BUILD."""
    idea = REPO / "idea.md"
    assert idea.exists(), "idea.md must exist"
    content = idea.read_text()
    assert "VERDICT: BUILD" in content, "idea.md must have VERDICT: BUILD"


def test_docs_have_real_content():
    """Each guide doc must have 300+ words of real content (no placeholders)."""
    doc_dir = REPO / "docs"
    md_files = list(doc_dir.rglob("*.md"))
    for md in md_files:
        content = md.read_text()
        words = content.split()
        assert len(words) >= 300, f"{md.relative_to(REPO)} must have at least 300 words of real content"
        # Check no excessive placeholder patterns
        ellipsis_count = content.count("...")
        assert ellipsis_count < 5, f"{md} has too many ellipsis placeholders"


def test_static_html_exists():
    """Static HTML site must exist and be valid."""
    html_file = REPO / "static" / "index.html"
    assert html_file.exists(), "static/index.html must exist"
    content = html_file.read_text()
    assert "<!DOCTYPE html>" in content or "<html" in content, "Must be a valid HTML file"


def test_csv_templates_exist():
    """CSV templates must exist for key categories."""
    csv_files = list(REPO.rglob("*.csv"))
    assert len(csv_files) >= 4, "Must have at least 4 CSV templates across categories"


def test_all_categories_have_docs():
    """All 4 categories must have at least one markdown doc."""
    categories = [
        "spreadsheet-templates",
        "mileage-trackers",
        "receipt-scanners",
        "tax-calendars",
    ]
    for cat in categories:
        cat_dir = REPO / "docs" / cat
        assert cat_dir.exists(), f"Category directory docs/{cat}/ must exist"
        docs = list(cat_dir.rglob("*.md"))
        assert len(docs) >= 1, f"Category docs/{cat}/ must have at least 1 markdown doc"


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])