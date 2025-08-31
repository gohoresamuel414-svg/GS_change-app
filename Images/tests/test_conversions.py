import pytest
from conversions import convert


def test_convert_euro_to_usd():
    assert round(convert(100, 'euro', 'usd'), 2) == 103.00


def test_convert_same_currency():
    assert convert(50, 'xof', 'xof') == 50


def test_unknown_currency():
    with pytest.raises(ValueError):
        convert(10, 'btc', 'usd')


def test_unsupported_conversion():
    # if conversion mapping missing
    with pytest.raises(ValueError):
        convert(10, 'usd', 'btc')
