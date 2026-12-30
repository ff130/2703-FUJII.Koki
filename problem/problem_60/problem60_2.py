def is_prime(n):
    """決定的ミラー・ラビン判定(n < 3.3e24 で正確)"""
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
    for p in small:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    # n < 3,215,031,751 なら底 2, 3, 5, 7 で決定的
    bases = (2, 3, 5, 7) if n < 3215031751 else small
    for a in bases:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def next_prime(n):
    """n より大きい最小の素数"""
    n += 1
    while not is_prime(n):
        n += 1
    return n


def concat(p, q):
    return p * 10 ** len(str(q)) + q


def solve(k=5):
    """集合の最大要素 p を小さい順に増やし、p を最大とする集合で和の最小を探す"""
    best = float("inf")
    seen = []  # これまでに扱った素数(昇順)
    nbr = {}  # nbr[q] = q より小さく、q と条件を満たす素数の集合

    def dfs(cs, need, total):
        # cs: 昇順の候補。選んだ q より小さい候補から次を選ぶ
        nonlocal best
        if need == 0:
            best = min(best, total)
            return
        for i, q in enumerate(cs):
            t = total + q
            # 残り need-1 個は cs[0] 以上。q が大きくなるほど悪化するので打ち切り
            if t + (need - 1) * cs[0] >= best:
                break
            nq = nbr[q]
            nxt = [r for r in cs[:i] if r in nq]
            if len(nxt) >= need - 1 and t + sum(nxt[: need - 1]) < best:
                dfs(nxt, need - 1, t)

    p = 1
    while True:
        p = next_prime(p)
        # 和は最大要素 p 以上なので、p >= best なら確定
        if p >= best:
            return best
        if k == 1:
            return p
        # 2 と 5 は後ろに繋げると必ず合成数になるので除外
        if p in (2, 5):
            continue
        # ほかの k-1 個はそれぞれ 3 以上なので、相手 q の上限を絞る
        cap = best - p - 3 * (k - 2)
        s = set()
        for q in seen:
            if q >= cap:
                break
            # 3 以外で p%3 != q%3 だと、連結した数の各桁の和が 3 の倍数になる
            if p != 3 and q != 3 and p % 3 != q % 3:
                continue
            if is_prime(concat(p, q)) and is_prime(concat(q, p)):
                s.add(q)
        nbr[p] = s
        seen.append(p)
        if len(s) >= k - 1:
            dfs(sorted(s), k - 1, p)


def test_example():
    b = solve(4)
    expected = 792
    assert b == expected


def test_tema():
    b = solve(5)
    expected = 26033
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(5)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
