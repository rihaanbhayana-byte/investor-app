"""Risk scoring: the timeline limits how much risk a plan can take."""
from app import risk

BOLD = {"market_drop": "buy_more", "priority": "growth", "experience": "lot", "income": "very_stable", "emergency_fund": "yes"}


def test_short_goal_gets_steady_saver():
    assert risk.score_answers(BOLD, 2)["risk_level"] == "conservative"


def test_house_deposit_in_six_years_is_not_growth_seeker():
    r = risk.score_answers(BOLD, 6)
    assert r["risk_level"] == "moderate" and r["capped_by_horizon"]
    assert "6 years" in r["explanation"]
    assert r["insight"]["confidence"]["label"] == "Set by your timeline: Balanced Builder"


def test_long_goal_keeps_growth_seeker():
    r = risk.score_answers(BOLD, risk.LONG_HORIZON)
    assert r["risk_level"] == "aggressive" and not r["capped_by_horizon"]


def test_cautious_answers_are_never_raised():
    calm = {"market_drop": "sell_all", "priority": "safety", "experience": "none", "income": "unstable", "emergency_fund": "no"}
    assert risk.score_answers(calm, 30)["risk_level"] == "conservative"
