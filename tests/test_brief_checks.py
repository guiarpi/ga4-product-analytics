from brief_checks import rule_breaks, revision_request


def test_finds_certainty_and_failure_words():
    text = ("## Key Findings\n1. Markets are uniform, confirming the leak is on the site.\n"
            "2. Three landing pages fail on entry traffic.\n")
    rules = [b["rule"][:7] for b in rule_breaks(text)]
    assert rules == ["rule 12", "rule 12"]
    assert rule_breaks(text)[0]["words"] == "confirming"


def test_confirm_is_allowed_in_what_to_measure_next():
    text = "## Key Findings\nPages underperform.\n\n## What to Measure Next\n1. A test that would confirm or refute it.\n"
    assert rule_breaks(text) == []


def test_word_boundaries_and_other_rules():
    assert rule_breaks("Product detail matters; details failover.") == []          # no 'fail', no 'product page'
    hits = rule_breaks("The site average, not a benchmark. Users saw the PDP.")
    assert [h["rule"][:6] for h in hits] == ["rule 5", "rule 4"]


def test_revision_request_lists_each_break():
    req = revision_request(rule_breaks("## Key Findings\nThis proves it.\n"))
    assert '"proves"' in req and "Keep every number" in req


def test_test_lengths_must_be_a_minimum():
    for text in ("The test will run for 2 weeks.", "The experiment would take 6 weeks.",
                 "Bags (test runs for 2 weeks)."):
        assert [b["rule"][:7] for b in rule_breaks(text)] == ["rule 14"], text
    assert rule_breaks("The test needs at least 2 weeks at full reach.") == []
