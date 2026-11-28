"""Rectangular degree certificates.  The square endpoint is in check_fifty."""
from itertools import accumulate
from math import comb

from check_fifty import balanced_pairs, cost_prefix, partitions, tests


def deficit_cap(side, other, edges):
    excess = edges - 7*side
    for a in range(1, (side-excess)//2 + 1):
        t = excess+a
        if 0 <= t <= side and balanced_pairs(other, 8*t) > comb(t, 2):
            return a-1
    return None


def lists(side, other, edges, low, high, cap):
    for b in range(cap+1):
        for small in partitions(b, 7-low):
            for large in partitions(edges-7*side+b, high-7):
                sevens = side-len(large)-len(small)
                if sevens < 0:
                    continue
                seq = tuple(7+d for d in large) + (7,)*sevens
                seq += tuple(7-d for d in reversed(small))
                if all(balanced_pairs(other, s) <= comb(t,2)
                       for t,s in enumerate(accumulate(seq),1)):
                    yield seq


def possible(left, right):
    for weight in (0, 1, 2):
        costs = cost_prefix(right, weight)
        if any(costs[s] > comb(t, 2) + weight*(len(left)-1)*t
               for t,s in tests(left)):
            return False
    return True


def instance(cols, edges, min_col):
    row_cap = deficit_cap(50, cols, edges)
    col_cap = deficit_cap(cols, 50, edges)
    if row_cap is None or col_cap is None:
        return None
    max_row = (49+col_cap)//6
    max_col = (cols-1+row_cap)//6
    rows = list(lists(50,cols,edges,0,max_row,row_cap))
    columns = list(lists(cols,50,edges,min_col,max_col,col_cap))
    pairs = [(a,b) for a in rows for b in columns if possible(a,b) and possible(b,a)]
    return len(rows), len(columns), len(pairs)


def endpoint():
    from collections import Counter
    columns = [c for c in lists(57,50,401,0,12,14)
               if sum(comb(x,2) for x in c) <= comb(50,2)]
    rows = []
    for surplus in range(1,17):
        for up in partitions(surplus,2):
            for down in partitions(surplus-1,8):
                a = tuple(8+x for x in up)+(8,)*(50-len(up)-len(down))
                a += tuple(8-x for x in reversed(down))
                if all(balanced_pairs(57,s)<=comb(t,2) for t,s in tests(a)):
                    rows.append(a)
    survivors = Counter(tuple(x-8 for x in a if x != 8) for a in rows for b in columns
                        if possible(a,b) and possible(b,a))
    print("401 endpoint",len(rows),len(columns),survivors)
    assert survivors == {(1,):66,(2,-1):34,(1,1,-1):52,(1,1,1,-1,-1):15}


def plane_witnesses():
    from itertools import combinations, product
    points = [p for p in product(range(7),repeat=3) if next((x for x in p if x),0)==1]
    def incident(p,l):
        return sum(x*y for x,y in zip(p,l))%7 == 0
    basis = [(1,0,0),(0,1,0),(0,0,1),(1,1,1)]
    sides = {ij:next(l for l in points if all(incident(basis[i],l) for i in ij))
             for ij in combinations(range(4),2)}
    diag = [next(p for p in points if incident(p,sides[a]) and incident(p,sides[b]))
            for a,b in combinations(sides,2) if not set(a)&set(b)]
    for h,expected in enumerate((400,399,392,386,381,375,370)):
        if h >= 5 or h == 0:
            removed_pts = basis+diag
            removed_lines = list(sides.values())[:h]
        else:
            removed_lines = basis[:h]
            removed_pts = sorted(points,key=lambda p:-sum(incident(p,l) for l in removed_lines))[:7]
        keep_lines = set(points)-set(removed_lines)
        rows = [{l for l in keep_lines if incident(p,l)} for p in points if p not in removed_pts]
        assert len(rows)==50 and len(keep_lines)==57-h
        assert all(len(a&b)<=1 for a,b in combinations(rows,2))
        degrees = [len(a) for a in rows]+[sum(l in a for a in rows) for l in keep_lines]
        assert min(degrees)>=2 and max(degrees)<=8 and sum(degrees)==2*expected
        yield 57-h, expected, rows, (min(degrees),max(degrees))


if __name__ == "__main__":
    for cols,edges,low in [(51,371,0),(52,376,0),(53,382,0),(54,387,6),(55,393,7)]:
        result = instance(cols,edges,low)
        print(cols,edges,low,result)
        assert result[2] == 0
    assert balanced_pairs(56,400)>comb(50,2)
    endpoint()
    for cols, expected, _, span in plane_witnesses():
        print("plane witness",cols,expected,"degree range",*span)
