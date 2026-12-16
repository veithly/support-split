from math import gcd, prod
from random import Random
from unittest import TestCase
from support_split import split, split_many


def trial(n, base):
    supported = 1
    d = 2
    while d * d <= n:
        while n % d == 0:
            if base % d == 0:
                supported *= d
            n //= d
        d += 1
    if n != 1 and base % n == 0:
        supported *= n
    return supported


class SupportTests(TestCase):
    def test_repeated_powers(self):
        a, b = 2**16385 * 3**4301, 7**1235
        self.assertEqual(split(a * b, 6), (a, b))
        self.assertEqual(split(a * b, 7), (b, a))

    def test_identity_and_empty(self):
        self.assertEqual(split(1, 1), (1, 1))
        self.assertEqual(split_many([], [9]), [])
        self.assertEqual(split_many([4, 11, 1], []), [(1, 4), (1, 11), (1, 1)])

    def test_overlap(self):
        self.assertEqual(split_many([12, 12, 45, 105, 72], [10, 14]),
                         [(4, 3), (4, 3), (5, 9), (35, 3), (8, 9)])

    def test_trial_oracle(self):
        rng = Random(914)
        for _ in range(240):
            row = [rng.randrange(1, 100000) for _ in range(rng.randrange(1, 34))]
            bases = [rng.randrange(1, 100) for _ in range(rng.randrange(10))]
            expected = []
            for n in row:
                a = trial(n, prod(bases))
                expected.append((a, n // a))
                self.assertEqual(gcd(n // a, prod(bases)), 1)
                self.assertEqual(split(n, prod(bases)), expected[-1])
            self.assertEqual(split_many(iter(row), iter(bases)), expected)

    def test_validation(self):
        for bad, error in [(False, TypeError), (1.25, TypeError), ("3", TypeError),
                           (0, ValueError), (-8, ValueError)]:
            with self.assertRaises(error):
                split(1, bad)
            with self.assertRaises(error):
                split_many([1, bad], [])
            with self.assertRaises(error):
                split_many([], [bad])
