"""Coach answers end with the disclaimer once, never twice."""
from app import guardrails as g


def test_duplicate_disclaimers_become_one():
    text = "Index funds spread your money.\n\nEducational only, not financial advice.\n\n*Educational only, not financial advice.*"
    out = g.check_output(text)
    assert out.lower().count("not financial advice") == 1 and out.endswith(g.DISCLAIMER)


def test_other_wordings_are_merged():
    text = "ETFs trade like stocks.\nThis is not financial advice.\n\n_Educational only, not financial advice._"
    assert g.check_output(text).lower().count("financial advice") == 1


def test_answer_without_disclaimer_is_unchanged():
    assert g.check_output("A bond is a loan to a company.") == "A bond is a loan to a company."


def test_risky_answer_gets_the_caution_only():
    out = g.check_output("This fund is a sure thing.\n\nEducational only, not financial advice.")
    assert out.lower().count("not financial advice") == 1 and out.endswith(g.CAUTION.strip()[-30:])


def test_disclaimer_inside_a_sentence_is_kept():
    text = "Remember this is not financial advice for your situation, so check with a pro."
    assert g.check_output(text) == text
