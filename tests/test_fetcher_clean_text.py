from backend.fetcher import clean_text


def test_midsentence_phrases_are_kept():
    s = "Officials urged residents to subscribe to alerts as the storm approached the coast."
    assert clean_text(s) == s
    s = "The court said this article of the treaty bars strikes on hospitals."
    assert clean_text(s) == s


def test_footer_boilerplate_is_removed():
    assert clean_text("Talks stall. Read more") == "Talks stall."
    assert clean_text("Talks stall Read more »") == "Talks stall"
    assert clean_text("Rain hit the north [&#8230;] The post Foo appeared first on Bar") == "Rain hit the north […]"
    assert clean_text("Rain fell. Subscribe to our newsletter") == "Rain fell."


def test_tags_urls_and_limit():
    assert clean_text("<p>Hi <b>there</b> https://x.y/z ok</p>") == "Hi there ok"
    assert len(clean_text("a" * 50, limit=10)) == 10
