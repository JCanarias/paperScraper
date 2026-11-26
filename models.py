from dataclasses import dataclass, field

# How much of a long title, and how many authors, the console shows.
MAX_TITLE_LENGTH_SHOWN = 100
MAX_AUTHORS_SHOWN = 3


@dataclass
class Author:
    id: str
    name: str
    works_count: int
    institutions: list[str]


@dataclass
class Paper:
    title: str
    year: int | None
    doi: str | None
    pdf_urls: list[str]
    downloaded: bool = False
    authors: list[str] = field(default_factory=list)
    # Extra details that are written into the PDF so Calibre can read them.
    publication_date: str | None = None
    journal: str | None = None
    volume: str | None = None
    publisher: str | None = None
    language: str | None = None
    isbn: str | None = None
    # Other identifiers ("openalex", "pmid", "issn", "gutenberg"...); Calibre keeps them all.
    identifiers: dict[str, str] = field(default_factory=dict)
    # Where the work was found ("Gutenberg", "Internet Archive"...), shown when choosing books.
    source: str | None = None
    # Added to the file name when another work in the same list would get the same one.
    filename_tag: str | None = None
    # The user chose to download it; the ones still without a file can be retried later.
    wanted: bool = False
    # Already in the user's Calibre library (checked at every search).
    in_calibre: bool = False
    # Its file was sent to Calibre and Calibre confirmed it has it, so the local copy was deleted.
    # It stays "in Calibre" even if Calibre's record changes later, so it is never downloaded again.
    sent_to_calibre: bool = False
    # Calibre refused its file because it has a book with the same title (Calibre compares only titles):
    # the file stays in its folder and isn't sent again every day; the panel shows it for the user to decide.
    refused_by_calibre: bool = False
    # Daily checks that looked for its file in vain, and the day of the last one ("2026-11-08"):
    # the more it has failed, the longer the daily check waits before trying again (daily_check.py).
    failed_checks: int = 0
    last_check: str | None = None
    # The day each slow PDF finder last looked for it in vain ({"SeleniumSciHubFinder": "2026-11-20"}):
    # it isn't asked again until work_search.FINDER_RETRY_DAYS have passed, even if the work gets new links.
    finder_misses: dict[str, str] = field(default_factory=dict)
    # The other places where the same work was found (duplicates.combine): a work found only in
    # Internet Archive or Google Books is doubtful and the user is asked first (reviews.py).
    also_found_in: list[str] = field(default_factory=list)
    # The user's decision on it: "pending" (asked, no answer yet), "accepted", or "rejected"
    # (never downloaded again, also after a new search of the author).
    review: str | None = None
    # The id of the Telegram question about it (its buttons carry it).
    review_id: str | None = None

    def all_identifiers(self) -> dict[str, str]:
        """DOI, ISBN and the other ids of the work, with the lowercase scheme names Calibre uses."""
        identifiers = {"doi": self.doi, "isbn": self.isbn, **self.identifiers}
        return {scheme.lower(): value for scheme, value in identifiers.items() if value}

    def best_date(self) -> str | None:
        # With only a year, Calibre fills the month and day with today's; January 1st is less misleading.
        if self.publication_date:
            return self.publication_date
        if self.year:
            return f"{self.year}-01-01"
        return None


def short_authors(paper: Paper) -> str:
    if not paper.authors:
        return "autor desconocido"
    names = ", ".join(paper.authors[:MAX_AUTHORS_SHOWN])
    if len(paper.authors) > MAX_AUTHORS_SHOWN:
        names += " et al."
    return names
