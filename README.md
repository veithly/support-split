# support-split

Split exact positive integers by prime support, without factoring any input.
Python 3.9+, standard library only. Copy `support_split.py` into your project.

The result is a pair (supported, coprime). Every prime dividing the base is
removed from the coprime part, **with its entire multiplicity in the input**.
For example, the gcd of 720 and 6 is 6, but the full supported part is 144.

```pycon
>>> from support_split import split, split_many
>>> split(720, 6)
(144, 5)
>>> split_many([72, 45, 49, 1], [2, 5])
[(8, 9), (5, 9), (1, 49), (1, 1)]
>>> split_many([15], [])
[(1, 15)]

```

For one number, start with the gcd and repeatedly square the shared part,
intersecting with the original number by gcd. Each positive prime exponent
doubles until it hits the original multiplicity. A fixed point therefore keeps
exactly the requested prime powers. This takes logarithmically many gcd steps
in the largest shared multiplicity.

For a batch, `split_many` accepts iterables and uses the union of all base
supports. A balanced product tree for the inputs lets a single modular product
of bases trickle down as remainders at the leaves. Duplicates and common factors
among input values are fine. The tree uses extra memory; prefer `split` for
independent streaming queries. Empty bases share no primes. Nonpositive integers
raise ValueError; booleans and non-integers raise TypeError.

Run `python -m unittest -v` and `python -m doctest README.md`. MIT licensed.
