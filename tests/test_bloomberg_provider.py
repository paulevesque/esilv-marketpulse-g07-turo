import pytest

from providers.bloomberg_provider import get_bloomberg_identifier


def test_get_bloomberg_identifier_nominal():
    assert get_bloomberg_identifier("AAPL") == "AAPL US Equity"


def test_get_bloomberg_identifier_unknown_ticker_raises():
    with pytest.raises(ValueError):
        get_bloomberg_identifier("UNKNOWN")
