"""Exact finite examples of prescribed Buchweitz excesses. Python 3.9+."""
from itertools import product


def construct(values, extra=0, shift=0, parity=0):
    n = len(values) + 1
    u = [0, 0] + [x-y for x, y in zip(values, (1,) + values)] + [0]
    M = max(1, *map(abs, u))
    a = (38*M+3)*n+1+extra
    assert 0 <= shift <= min(extra, 2*n-1) and parity in (0,1)
    d = 8*M*n-6*M-3-parity
    L = 2*n*a-shift
    F = {0, a, a+1, a+2, a+3}
    b = 6*n
    if parity:
        F.add(n*a+b+1)
    for _ in range(6*M-1):
        F.add(n*a+b)
        b += 3*n
    for h in range(1, 5*M+1):
        r = b+n-1
        F.add(n*a+r)
        for k in range(1, n):
            i = n+1-k
            r -= h <= 3*M+u[i]-u[i+1]
            F.add((n+k)*a+r)
        b += 4*n
    assert b < a and len(F) == 5*M*n+6*M+4+parity and max(F) <= L-2
    c, m = 2*L+d, L+d
    assert m < c <= 2*m and c <= 170*M*n*n + 4*n*extra
    return F, L, c, m


def test(values, full=False, extra=0, shift=0, parity=0):
    N = len(values)+1
    F, L, c, m = construct(values, extra, shift, parity)
    # Represent a set by the binary integer with ones at its elements.
    low = (1 << L)-1
    sums = 1
    if full:
        G = set(range(1, m)) | {c-1-x for x in F}
        assert m not in G and max(G) == c-1 and len(G) == m-1+len(F)
        direct = 1
    for i in range(1, 2*N+2):
        old, sums = sums, 0
        for x in F:
            sums |= old << x
        sums &= low
        size = bin(sums).count("1")+i*(c-2)+1-L
        if full:
            prev, direct = direct, 0
            for x in G:
                direct |= prev << x
            assert bin(direct).count("1") == size
        excess = size - (2*i-1)*(m-2+len(F))
        if i <= N:
            assert excess == ((1,)+values)[i-1]
        else:
            assert excess < 0 and excess < last
        last = excess
    return c


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without optimization.")
    for G, expected in [
        (set(range(1, 75)) | {139, 146, 147}, {2: -2, 3: -4, 9: 2}),
        (set(range(1, 36)) | {42, 46, 65, 66, 70, 71}, {2: 1, 3: 0, 4: 1}),
    ]:
        sums = {0}
        for n in range(1, max(expected)+1):
            sums = {x+y for x in sums for y in G}
            if n in expected:
                assert len(sums)-(2*n-1)*(len(G)-1) == expected[n]
        print("Gapset of genus", len(G), "excesses by order", expected)
    for alphabet, limit in [((0, 1), 11), ((-2, -1, 0, 1, 2), 5)]:
        count = 0
        for N in range(2, limit+1):
            for v in product(alphabet, repeat=N-1):
                test(v, full=N <= 3 and alphabet == (0, 1))
                count += 1
        print(count, "prefixes over", alphabet, "through N =", limit)
    test((1, 0, 1), full=True, extra=17)
    print("All orders 1 through 2N+1 counted below the cutoff.")
    print("Full gapset sums counted for six binary cases through N = 3")
    print("and for (1, 0, 1) with the spacing enlarged by 17.")
    for v in [(0,), (1,0,1), (-2,2,-2,1)]:
        n = len(v)+1
        cs = {test(v, extra=2*n-1, shift=s, parity=e)
              for s in range(2*n) for e in range(2)}
        assert cs == set(range(max(cs)-4*n+1, max(cs)+1))
        print(v, "conductors", min(cs), "through", max(cs))
