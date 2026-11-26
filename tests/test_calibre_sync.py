import pytest

import calibre_sync
from downloader import build_filename
from models import Paper


class LibraryWithThatTitle:
    """A Calibre library that refuses every file, as it does when it has a book with the same title."""

    def upload(self, file_path, paper):
        return None


@pytest.fixture
def downloaded_introduction(tmp_path):
    paper = Paper(title="Introduction", year=1790, doi=None, pdf_urls=[], authors=["Immanuel Kant"])
    (tmp_path / build_filename(paper)).write_bytes(b"%PDF-1.7")
    return paper, tmp_path


def test_a_file_refused_by_calibre_stays_and_is_not_sent_again(downloaded_introduction, monkeypatch):
    paper, folder = downloaded_introduction
    monkeypatch.setattr(calibre_sync, "connected_library", LibraryWithThatTitle())
    assert calibre_sync.waits_for_calibre(paper, folder)

    assert calibre_sync.send_file(paper, folder) == "duplicate"

    assert paper.refused_by_calibre
    assert (folder / build_filename(paper)).exists()
    assert not calibre_sync.waits_for_calibre(paper, folder)


def test_a_work_without_its_file_doesnt_wait_for_calibre(tmp_path):
    paper = Paper(title="Logik", year=1800, doi=None, pdf_urls=[], authors=["Immanuel Kant"])
    assert not calibre_sync.waits_for_calibre(paper, tmp_path)
