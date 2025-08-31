from conversions import convert


def test_convert_euro_to_usd():
    assert round(convert(100, 'euro', 'usd'), 2) == 103.00


def test_convert_same_currency():
    assert convert(50, 'xof', 'xof') == 50


def test_zero_amount():
    assert convert(0, 'euro', 'usd') == 0


def test_large_amount():
    res = convert(1_000_000, 'euro', 'jpy')
    assert res > 0


def test_rounding():
    # ensure reasonable rounding behavior
    assert round(convert(1, 'euro', 'usd'), 2) == round(1.03, 2)


def test_unknown_currency():
    import pytest
    with pytest.raises(ValueError):
        convert(10, 'btc', 'usd')


def test_unsupported_conversion():
    import pytest
    with pytest.raises(ValueError):
        convert(10, 'usd', 'btc')
