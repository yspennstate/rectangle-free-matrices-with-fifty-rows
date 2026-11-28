"""Hafner's coordinates over F5 and a diagonal augmentation."""
from collections import Counter
from itertools import combinations, product


def construction():
    vertices = list(product(range(2), range(5), range(5)))

    def neighbors(v):
        kind, x, y = v
        if kind == 0:
            return {(0, x, (y + step) % 5) for step in (-1, 1)} | {
                (1, m, (y - m*x) % 5) for m in range(5)}
        return {(1, x, (y + step) % 5) for step in (-2, 2)} | {
            (0, a, (x*a + y) % 5) for a in range(5)}

    base = {v: neighbors(v) for v in vertices}
    high = {v for v in vertices if
            (v[0] == 0 and v[2] == v[1]**2 % 5) or
            (v[0] == 1 and (v[1]**2 + 4*v[2]) % 5 in (2, 3))}
    assert len(high) == 15
    assert all(len(base[v]) == 7 and v not in base[v] and
               all(v in base[w] for w in base[v]) for v in vertices)
    assert all(not (base[v] & high) for v in high)
    assert all(len(base[v] & base[w]) == int(w not in base[v])
               for v, w in combinations(vertices, 2))
    rows = {v: (base[v] | {v} if v in high else base[v]) for v in vertices}
    return base, rows, high


def main():
    base, rows, high = construction()
    counts = Counter(map(len, rows.values()))
    pairs = Counter(len(rows[v] & rows[w]) for v, w in combinations(rows, 2))
    assert counts == {7: 35, 8: 15} and pairs == {0: 70, 1: 1155}
    assert sum(map(len, rows.values())) == 365
    # Direct column-pair multiplicity, independent of intersecting row sets.
    multiplicity = Counter(pair for row in rows.values() for pair in combinations(sorted(row), 2))
    assert max(multiplicity.values()) == 1 and len(multiplicity) == 1155
    assert all(rows[v] & high == {v} for v in high)
    triples = {v: rows[v] & high for v in rows if v not in high}
    assert all(len(s) == 3 for s in triples.values())
    assert len({tuple(sorted(p)) for t in triples.values() for p in combinations(t, 2)}) == 105
    missing = {v: {w for w in rows if w != v and not (rows[w] & rows[v])} for v in rows}
    assert all(not missing[v] for v in high)
    assert all(len(missing[v]) == 4 and missing[v] == (base[v] - high) for v in triples)
    assert all(not (missing[v] & missing[w]) for v in missing for w in missing[v])
    print("Matrix: 365 ones, 15 degrees eight and 35 degrees seven on each side.")
    print("All 1225 row pairs: 1155 intersect once, 70 are disjoint. Column-pair audit agrees.")
    print("High matching: 15. Low triples: 35. High pairs covered exactly once: 105.")
    print("Missing joins: 70, on 35 vertices of degree four, no triangles.")
    # Adding a single diagonal at a low vertex breaks the rectangle condition.
    for v in triples:
        assert any(len((rows[v] | {v}) & rows[w]) >= 2 for w in high)
    print("All 35 possible further diagonal insertions produce rectangles.")


if __name__ == "__main__":
    main()
