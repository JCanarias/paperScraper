from models import Paper
from pdf_finders.doi_page import DoiPageFinder


def paper_with_doi(doi):
    return Paper(title="Kant y la libertad", year=2010, doi=doi, pdf_urls=[], authors=["Ana López"])


def test_each_work_with_a_doi_gets_its_doi_page():
    papers = [paper_with_doi("10.15581/009.43.1"), paper_with_doi(None), paper_with_doi("10.12775/SetF.2019.001")]

    assert DoiPageFinder().find_pdf_urls(papers) == {
        0: ["https://doi.org/10.15581/009.43.1"],
        # DOIs are not case sensitive, and the finders get them in lower case.
        2: ["https://doi.org/10.12775/setf.2019.001"],
    }
