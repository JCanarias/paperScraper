from sources.europeana import original_title

ORIGINAL = "Von der Macht des Gemüths durch den blossen Vorsatz seiner krankhaften Gefühle Meister zu sein"
TRANSLATION = "To be master of the power of the mind by the elaborate intent of his morbid feelings"


def test_the_library_title_wins_over_the_english_machine_translation():
    record = {"title": [TRANSLATION, ORIGINAL], "language": ["de"],
              "dcTitleLangAware": {"de": [ORIGINAL], "en": [TRANSLATION]}}
    assert original_title(record) == ORIGINAL


def test_a_title_of_unknown_language_is_taken_before_the_translation():
    record = {"title": [TRANSLATION], "language": ["mul"],
              "dcTitleLangAware": {"en": [TRANSLATION], "def": [ORIGINAL]}}
    assert original_title(record) == ORIGINAL


def test_an_english_work_keeps_its_english_title():
    record = {"title": ["Critique of pure reason"], "language": ["en"],
              "dcTitleLangAware": {"en": ["Critique of pure reason"]}}
    assert original_title(record) == "Critique of pure reason"


def test_without_titles_by_language_the_first_title_is_used():
    assert original_title({"title": [" Kritik der reinen Vernunft "]}) == "Kritik der reinen Vernunft"
