import math
import unittest
from lab import lab10


def same(value, expected):
    if isinstance(expected, (float, int)):
        if not math.isclose(value, expected, rel_tol=1e-9, abs_tol=1e-10):
            raise AssertionError(f"Observed {value}, expected {expected}")
    else:
        for x, y in zip(value, expected, strict=True):
            same(x, y)


class Chapter10(unittest.TestCase):
    def test_experiment(self):
        r = lab10(None)
        same(r['joint'], [-3.2, 9, -2])
        same(r['last'], [-2.5, 9, -1])
        same(r['empty'] is None, True)


if __name__ == "__main__":
    unittest.main()
