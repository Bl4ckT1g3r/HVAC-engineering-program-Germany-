import unittest

from hvac import estimate_heating_load


class HeatingLoadTests(unittest.TestCase):
    def test_calculation(self):
        result = estimate_heating_load(25.0, 2.8, 20.0)
        self.assertAlmostEqual(result, 1400.0)

    def test_invalid_area(self):
        with self.assertRaises(ValueError):
            estimate_heating_load(0, 2.8, 20.0)


if __name__ == "__main__":
    unittest.main()
