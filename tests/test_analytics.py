import pytest

from analytics import (
    align_series,
    calculate_average,
    calculate_base_100,
    calculate_daily_returns,
    calculate_max_close,
    calculate_period_return,
    calculate_relative_performance,
)


# Fixture : des prix AAPL partagés par plusieurs tests (bonus)
@pytest.fixture
def prix_aapl():
    return [
        {"date": "2026-09-01", "ticker": "AAPL", "close": 100.0},
        {"date": "2026-09-02", "ticker": "AAPL", "close": 105.0},
        {"date": "2026-09-03", "ticker": "AAPL", "close": 110.0},
    ]


# 1. Cas nominal : une entrée habituelle donne le résultat attendu
def test_calculate_period_return_nominal(prix_aapl):
    resultat = calculate_period_return(prix_aapl)
    assert resultat == pytest.approx(10.0)


# 2. Valeur connue : (255 / 250 - 1) * 100 = 2 %, calculé à la main
def test_calculate_period_return_valeur_connue():
    prix = [
        {"date": "2026-09-01", "ticker": "AAPL", "close": 250.0},
        {"date": "2026-09-02", "ticker": "AAPL", "close": 255.0},
    ]
    resultat = calculate_period_return(prix)
    assert resultat == pytest.approx(2.0)


# 3. Cas limite : un seul prix, le rendement est nul
def test_calculate_period_return_un_seul_prix():
    prix = [{"date": "2026-09-01", "ticker": "AAPL", "close": 250.0}]
    resultat = calculate_period_return(prix)
    assert resultat == 0


# 3 bis. Cas limite : deux séries sans date commune
def test_align_series_sans_date_commune():
    instrument = [{"date": "2026-09-01", "ticker": "AAPL", "close": 250.0}]
    benchmark = [{"date": "2026-09-02", "ticker": "SP500", "close": 6600.0}]
    resultat = align_series(instrument, benchmark)
    assert resultat == ([], [])


# 4. Cas d'erreur : une liste vide lève une ValueError
def test_calculate_average_liste_vide():
    with pytest.raises(ValueError):
        calculate_average([], "close")


def test_calculate_average_nominal(prix_aapl):
    resultat = calculate_average(prix_aapl, "close")
    assert resultat == pytest.approx(105.0)


def test_calculate_base_100_commence_a_100(prix_aapl):
    resultat = calculate_base_100(prix_aapl)
    assert resultat[0]["value"] == 100.0
    assert resultat[2]["value"] == pytest.approx(110.0)


# Bonus : le même test sur plusieurs jeux de données
@pytest.mark.parametrize(
    "rendement_instrument, rendement_benchmark, attendu",
    [
        (2.0, 0.5, 1.5),
        (5.0, 5.0, 0.0),
        (-1.0, 3.0, -4.0),
    ],
)
def test_calculate_relative_performance(rendement_instrument, rendement_benchmark, attendu):
    resultat = calculate_relative_performance(rendement_instrument, rendement_benchmark)
    assert resultat == pytest.approx(attendu)


def test_calculate_daily_returns_valeurs_connues(prix_aapl):
    resultat = calculate_daily_returns(prix_aapl)
    assert resultat == pytest.approx([5.0, 100 * (110 / 105 - 1)])


def test_calculate_daily_returns_un_seul_prix(prix_aapl):
    assert calculate_daily_returns(prix_aapl[:1]) == []


def test_calculate_period_return_vide_leve_value_error():
    with pytest.raises(ValueError):
        calculate_period_return([])


def test_calculate_max_close_nominal(prix_aapl):
    resultat = calculate_max_close(prix_aapl)
    assert resultat == 110.0


def test_calculate_max_close_liste_vide():
    with pytest.raises(ValueError):
        calculate_max_close([])
