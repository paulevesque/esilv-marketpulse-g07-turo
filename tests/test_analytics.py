import pytest

from analytics import (
    align_series,
    calculate_average_close,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)


def make_rows(closes, ticker="AAPL"):
    return [
        {"date": f"2026-01-{day:02d}", "ticker": ticker, "close": close}
        for day, close in enumerate(closes, start=1)
    ]


def test_calculate_period_return_nominal():
    resultat = calculate_period_return(make_rows([100.0, 105.0, 110.0]))
    assert resultat == pytest.approx(10.0)


def test_calculate_period_return_known_value():
    # (187.42 / 172.80 - 1) * 100, calculé à la main : 8.4606...
    resultat = calculate_period_return(make_rows([172.80, 180.00, 187.42]))
    assert resultat == pytest.approx(8.460648, rel=1e-6)


def test_calculate_period_return_single_row_is_zero():
    resultat = calculate_period_return(make_rows([150.0]))
    assert resultat == 0


def test_calculate_relative_performance_nominal():
    assert calculate_relative_performance(8.5, 3.0) == pytest.approx(5.5)


def test_calculate_base_100_starts_at_100():
    resultat = calculate_base_100(make_rows([50.0, 75.0]))
    assert [row["value"] for row in resultat] == [100.0, 150.0]


def test_align_series_keeps_only_common_dates():
    instrument = make_rows([1.0, 2.0, 3.0])
    benchmark = make_rows([10.0, 20.0], ticker="SP500")[1:]

    aligned_instrument, aligned_benchmark = align_series(instrument, benchmark)

    assert [row["date"] for row in aligned_instrument] == ["2026-01-02"]
    assert [row["date"] for row in aligned_benchmark] == ["2026-01-02"]


def test_align_series_empty_input():
    assert align_series([], make_rows([1.0])) == ([], [])


def test_calculate_average_close_nominal():
    assert calculate_average_close(make_rows([100.0, 110.0, 120.0])) == pytest.approx(110.0)


def test_calculate_average_close_empty_raises():
    with pytest.raises(ValueError):
        calculate_average_close([])
