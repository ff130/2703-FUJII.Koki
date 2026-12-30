from itertools import permutations


def solve(digits="0123456789"):
    # 桁数の釣り合いから m は高々2桁。
    # 数字の和 S について、積の連結の数字の和 ≡ m × (S - m) (mod 9) が S と合う m だけを調べる。
    # a は下の桁から1桁ずつ作り、決まった積の下の桁の重複で枝刈りする。
    # a の組は順序を無視して数え(各 a は残りの最小の数字を含む)、
    # 最後に積の並べ方をすべて試して最大値を取る。
    digs = sorted(int(c) for c in digits)
    n = len(digs)
    s = sum(digs)
    full = 0
    for d in digs:
        full |= 1 << d
    best = -1

    def dfs(m, src_mask, prod_mask, prod_len, products):
        nonlocal best
        if src_mask == full:
            if prod_mask == full and len(products) >= 2:
                for order in permutations(products):
                    v = int("".join(order))
                    if v > best:
                        best = v
            return
        if prod_mask == full:
            return
        rem = n - prod_len
        free = full & ~src_mask
        low = free & -free

        def grow(a_mask, a_len, top, carry, p_mask, p_low):
            if a_len > 0 and (top != 0 or a_len == 1) and (a_mask & low):
                head = str(carry) if carry else ""
                pm = p_mask
                ok = True
                for c in head:
                    bit = 1 << (ord(c) - 48)
                    if not (full & bit) or (pm & bit):
                        ok = False
                        break
                    pm |= bit
                plen = a_len + len(head)
                if ok and plen <= rem:
                    ns = src_mask | a_mask
                    r2 = n - bin(ns).count("1")
                    rem2 = rem - plen
                    if (r2 == 0 and rem2 == 0) or (r2 > 0 and rem2 >= r2):
                        products.append(head + p_low[::-1])
                        dfs(m, ns, pm, prod_len + plen, products)
                        products.pop()
            if a_len + 1 > rem:
                return
            for d in digs:
                bit = 1 << d
                if (src_mask | a_mask) & bit:
                    continue
                t = m * d + carry
                pd = t % 10
                pbit = 1 << pd
                if not (full & pbit) or (p_mask & pbit):
                    continue
                grow(a_mask | bit, a_len + 1, d, t // 10, p_mask | pbit,
                     p_low + str(pd))

        grow(0, 0, 0, 0, prod_mask, "")

    def ok_mod9(m):
        return (m * (s - m) - s) % 9 == 0

    for d1 in digs:
        if d1 == 0:
            continue
        if ok_mod9(d1):
            dfs(d1, 1 << d1, 0, 0, [])
        for d2 in digs:
            if d2 != d1 and ok_mod9(d1 * 10 + d2):
                dfs(d1 * 10 + d2, (1 << d1) | (1 << d2), 0, 0, [])
    return best


def test_example():
    b = solve("123456789")
    expected = 976835214
    assert b == expected
    b = solve("12345678")
    expected = 86457132
    assert b == expected
    b = solve("01236789")
    expected = 96183207
    assert b == expected


def test_tema():
    b = solve("0123456789")
    expected = 9857164023
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve("0123456789")
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
