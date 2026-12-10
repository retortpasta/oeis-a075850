"""Exact rational checks of the A075850 mean and its truncation error."""
from fractions import Fraction
from functools import lru_cache
from math import gcd, lcm

F = [0, 1]
while len(F) <= 56:
    F.append(F[-1] + F[-2])


def minimal(divisors):
    keep = []
    for d in sorted(set(divisors)):
        if all(d % e for e in keep):
            keep.append(d)
    return tuple(keep)


@lru_cache(None)
def avoid(ds):
    if not ds:
        return Fraction(1)
    d, rest = ds[0], ds[1:]
    if d == 1:
        return Fraction(0)
    return avoid(rest) - avoid(minimal(e//gcd(e, d) for e in rest))/d


def truncated(k):
    return 2 + sum(1-avoid(minimal(F[i:k+1])) for i in range(3, k+1))


def inclusion(k):
    total = Fraction(2)
    for mask in range(1, 1 << (k-2)):
        idx = [j for j in range(3, k+1) if mask & (1 << (j-3))]
        q = lcm(*(F[j] for j in idx))
        total += Fraction((idx[0]-2) * (-1)**(len(idx)+1), q)
    return total


def main():
    prefix = []
    for n in range(2, 2002):
        x, y = 1, n
        best = 2
        for j in range(3, 22):
            x, y = y, x+y
            assert (y % F[j] == 0) == ((n-1) % F[j] == 0)
            if y % F[j] == 0:
                best = j
        prefix.append(best)
    assert prefix[:20] == [2,3,4,3,5,4,2,6,4,5,2,4,7,3,5,6,2,4,2,5]
    small = truncated(16)
    assert small == inclusion(16) > Fraction(9,2)
    k = 55
    lo = truncated(k)
    hi = lo + Fraction(4*k+6, F[k+1])
    assert Fraction(452653331,10**8) < lo < hi < Fraction(452653332,10**8)
    print("A075850 exact checks passed. C_16 =", small)
    print("Decimal display of exact rational bounds:", float(lo), float(hi))


if __name__ == "__main__":
    main()
