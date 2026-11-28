"""Degree and two-step incidence certificates for C4-free 50-by-50 matrices."""
from collections import Counter
from functools import lru_cache
from itertools import accumulate, combinations_with_replacement
from math import comb


def balanced_pairs(slots, total):
    quotient, remainder = divmod(total, slots)
    return slots * comb(quotient, 2) + remainder * quotient


def partitions(total, largest=7):
    if total == 0:
        yield ()
    for first in range(min(total, largest), 0, -1):
        for rest in partitions(total - first, first):
            yield (first,) + rest


def profiles(edges):
    excess = edges - 350
    # t=26 in both instances. The next step beyond the cap forces at
    # least 8t edges at t vertices, exceeding their pair budget.
    cap = 25 - excess
    assert balanced_pairs(50, 8 * 26) > comb(26, 2)
    assert 50 - 26 >= cap + 1 and 10 * 6 - cap > 49
    for deficit in range(cap + 1):
        for deficits in partitions(deficit):
            for nines in range((excess + deficit) // 2 + 1):
                eights = excess + deficit - 2 * nines
                sevens = 50 - len(deficits) - eights - nines
                if sevens < 0:
                    continue
                degrees = (9,) * nines + (8,) * eights + (7,) * sevens
                degrees += tuple(7 - d for d in reversed(deficits))
                assert len(degrees) == 50 and sum(degrees) == edges
                sums = accumulate(degrees)
                if all(balanced_pairs(50, s) <= comb(t, 2)
                       for t, s in enumerate(sums, 1)):
                    yield degrees


@lru_cache(None)
def cost_prefix(opposite, weight):
    costs = sorted(j + weight * (d - 1) for d in opposite for j in range(d))
    return (0, *accumulate(costs))


@lru_cache(None)
def tests(side):
    return tuple((t, s) for t, s in enumerate(accumulate(side), 1)
                 if t == len(side) or side[t] != side[t - 1])


@lru_cache(None)
def deficit_units(side):
    return sum(max(0, 7 - d) for d in side)


def passes(selected, opposite):
    deficit = deficit_units(opposite)
    if selected[0] == 9 and (deficit < 5 or selected.count(9)*5 > deficit*6):
        return False
    for weight in (0, 1, 2):
        costs = cost_prefix(opposite, weight)
        for t, s in tests(selected):
            if costs[s] > comb(t, 2) + weight * 49 * t:
                return False
    return True


def main():
    for edges in (365, 366):
        choices = list(profiles(edges))
        survivors = []
        for left, right in combinations_with_replacement(choices, 2):
            if passes(left, right) and passes(right, left):
                survivors.append((left, right))
        print(edges, "one-side profiles", len(choices), "surviving unordered pairs", len(survivors))
        for left, right in survivors[:25]:
            print(sorted(Counter(left).items()), sorted(Counter(right).items()))
        expected = (8,) * 15 + (7,) * 35
        assert survivors == ([(expected, expected)] if edges == 365 else [])


if __name__ == "__main__":
    main()
