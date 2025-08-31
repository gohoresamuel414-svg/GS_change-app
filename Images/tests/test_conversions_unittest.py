import unittest
from conversions import convert


class TestConversions(unittest.TestCase):
    def test_convert_euro_to_usd(self):
        self.assertAlmostEqual(convert(100, 'euro', 'usd'), 103.00, places=2)

    def test_convert_same_currency(self):
        self.assertEqual(convert(50, 'xof', 'xof'), 50)

    def test_unknown_currency(self):
        with self.assertRaises(ValueError):
            convert(10, 'btc', 'usd')

    def test_unsupported_conversion(self):
        with self.assertRaises(ValueError):
            convert(10, 'usd', 'btc')


if __name__ == '__main__':
    unittest.main()
