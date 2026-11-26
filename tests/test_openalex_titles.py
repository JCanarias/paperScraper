import pytest

from sources.openalex import is_front_matter


@pytest.mark.parametrize("title", [
    "INTRODUCTION", "Glossary", "Further reading", "Chronology", "Presentación", "Índice", "Reviews",
    "Consejo editorial Director",
])
def test_issue_pages_and_generic_book_parts_are_not_works(title):
    assert is_front_matter(title)


@pytest.mark.parametrize("title", [
    "Introduction to the Critique of Judgment", "Kritik der reinen Vernunft", "Kleine Schriften", "", None,
])
def test_real_works_are_kept(title):
    assert not is_front_matter(title)
