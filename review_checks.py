"""Independent finite controls; Python exact integers throughout."""
from itertools import combinations, product


def nonoverlap(code, n):
    return all({w[:k] for w in code}.isdisjoint(w[-k:] for w in code)
               for k in range(1, n))


def split_outputs(n, L=(None, {'0'}), R=(None, {'1'})):
    k = len(L)
    factors = [(L[a], R[k-a]) for a in range(1, k)]
    words = frozenset(x+y for u, v in factors for x in u for y in v)
    assert len(words) == sum(len(u)*len(v) for u, v in factors)
    if k == n:
        assert nonoverlap(words, n)
        yield words
    else:
        for size in range(len(words)+1):
            for left in combinations(sorted(words), size):
                left = frozenset(left)
                yield from split_outputs(n, L+(left,), R+(words-left,))


def cliques(words, n, chosen=frozenset()):
    yield chosen
    for i, a in enumerate(words):
        yield from cliques([b for b in words[i+1:] if nonoverlap([a,b], n)],
                           n, chosen | {a})


def structure(n):
    outputs = list(split_outputs(n))
    candidates = ['0'+''.join(w)+'1' for w in product('01', repeat=n-2)]
    valid = [w for w in candidates if nonoverlap([w], n)]
    subcodes = 0
    for c in cliques(valid, n):
        assert any(c <= out for out in outputs)
        subcodes += 1
    print('actual partition trees, distinct A_n, normalized codes:', n,
          len(outputs),len(set(outputs)),subcodes)


def total(L, R, k):
    return sum(L[j] * R[k-j] for j in range(1,k))


def late_max(N, early, late_range=lambda s: (0,s)):
    L, R = [0,1], [0,1]
    for k, x in enumerate(early, start=2):
        s = total(L,R,k)
        assert 0 <= x <= s
        L.append(x)
        R.append(s-x)
    def dfs(k):
        s = total(L,R,k)
        if k == N:
            return s
        v = -1
        for a in late_range(s):
            L.append(a)
            R.append(s-a)
            v = max(v,dfs(k+1))
            L.pop(); R.pop()
        return v
    return dfs(len(L))


if __name__ == '__main__':
    for n in range(2,8):
        structure(n)
    tails = [1,0,0,0]
    for _ in range(24):
        tails = [sum(tails),*tails[:3]]
    # A separate direct test of all binary interiors via the complementary bitmask.
    avoiding = sum(not (x & (x>>1) & (x>>2) & (x>>3)) for x in range(1<<24))
    assert avoiding == sum(tails) == 7555935
    print('trailing zero states:', tails, 'bitmask enumeration:', avoiding)
    ps = [(0,0,0,1,1,2,4,8,15,29,56,108,208,401), (1,1,1)+(0,)*11]
    for early in ps:
        v = late_max(30,early)
        assert v == 7555935
        print('late endpoints exact max:', (1,)+early, v)
    # Extra boundary example (not a refutation of any source claim): n=10, d=4.
    values = [late_max(10,(0,1,1,x),lambda s: range(s+1)) for x in range(3)]
    assert values[1] == max(values) == max(values[0],values[2])+1
    print('below midpoint, exact optima at l_5=0,1,2:', values)
    # Two distinct enabled merges commute as forests but not as lists of moves.
    assert '01'+'01' == '0101'
