"""Verify RPS matchups and a submitted round."""

import pytest

import app as web
from game import determine_winner


@pytest.mark.unit
@pytest.mark.parametrize(
    ("player", "computer", "expected"),
    [
        ("rock", "rock", "tie"),
        ("rock", "paper", "lose"),
        ("rock", "scissors", "win"),
        ("paper", "rock", "win"),
        ("paper", "paper", "tie"),
        ("paper", "scissors", "lose"),
        ("scissors", "rock", "lose"),
        ("scissors", "paper", "win"),
        ("scissors", "scissors", "tie"),
    ],
)
def test_all_nine_outcomes(player, computer, expected):
    """Check every matchup from the player's perspective."""
    assert determine_winner(player, computer) == expected


@pytest.mark.integration
def test_rock_against_paper_displays_a_loss(monkeypatch):
    """Control the computer move and use the real route and rules."""
    monkeypatch.setattr(web.random, "choice", lambda _moves: "paper")
    response = web.app.test_client().post("/", data={"move": "rock"})
    page = response.get_data(as_text=True)

    assert response.status_code == 200
    assert 'data-outcome="lose"' in page
    assert "Computer wins" in page
    assert '<p class="choice-value">Rock ' in page
    assert '<p class="choice-value">Paper ' in page
