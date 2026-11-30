import datetime as dt

import requests

from models import Paper
from pdf_finders import core
from pdf_finders.core import CoreFinder, seconds_to_wait


def refusal(headers):
    response = requests.Response()
    response.status_code = core.TOO_MANY_REQUESTS
    response.headers.update(headers)
    return response


def answer(results):
    response = requests.Response()
    response.status_code = 200
    response.json = lambda: {"results": results}
    return response


def in_seconds(seconds):
    moment = dt.datetime.now(dt.timezone.utc) + dt.timedelta(seconds=seconds)
    return moment.strftime("%Y-%m-%dT%H:%M:%S+0000")


def test_waits_until_the_moment_core_gives():
    wait = seconds_to_wait(refusal({"X-RateLimit-Retry-After": in_seconds(60)}))

    assert 59 <= wait <= 61


def test_a_moment_already_past_waits_a_second():
    assert seconds_to_wait(refusal({"X-RateLimit-Retry-After": in_seconds(-30)})) == 1


def test_without_the_moment_waits_the_default():
    assert seconds_to_wait(refusal({})) == core.DEFAULT_WAIT_SECONDS


def test_the_search_goes_on_after_a_refusal_of_a_minute(monkeypatch):
    # The case of the daily check: CORE refuses for a minute after 10 requests and the search went
    # on retrying every 10 seconds until it gave up.
    responses = [refusal({"X-RateLimit-Retry-After": in_seconds(60)}),
                 answer([{"title": "Kant y la libertad moral", "downloadUrl": "https://repo.example/kant.pdf"}])]
    waits = []
    monkeypatch.setattr(core.requests, "get", lambda *args, **kwargs: responses.pop(0))
    monkeypatch.setattr(core.time, "sleep", waits.append)
    paper = Paper(title="Kant y la libertad moral", year=2010, doi=None, pdf_urls=[], authors=["Ana López"])

    assert CoreFinder().find_pdf_urls([paper]) == {0: ["https://repo.example/kant.pdf"]}
    assert len(waits) == 1 and waits[0] >= 59
