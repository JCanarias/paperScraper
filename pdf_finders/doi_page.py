"""The work's own page, reached through its DOI.

University journals (OJS: Anuario Filosófico, Scientia et Fides...) give the file on that page, in the
"citation_pdf_url" tag that downloader.fetch_work_file follows, although OpenAlex and Unpaywall often don't
count them as open access: 14 of 40 pending works with a DOI were downloaded this way on 2026-11-28.
The page is kept among the work's links, so it isn't given as a new link again.
"""
from pdf_finders.base import DoiPdfFinder

DOI_RESOLVER = "https://doi.org/"


class DoiPageFinder(DoiPdfFinder):

    def find_pdf_urls_by_doi(self, dois: list[str]) -> dict[str, list[str]]:
        return {doi: [DOI_RESOLVER + doi] for doi in dois}
