from itertools import permutations


def solve(digits="0123456789"):
    # 元の数の桁数の和は n、積 m×a の桁数は len(a)+len(m)-1 以上なので、
    # k(len(m)-1) <= len(m) かつ k >= 2 より、m は高々2桁。
    # a は下の桁から1桁ずつ決める。積の下の桁は a の下の桁だけで決まるので、
    # 積の数字の重複をその場で検出して枝刈りできる。
    # a の集合が同じなら並べ方は後で最大になるように選べるので、
    # 各 a は「残っている元の数字のうち最小のもの」を含むものに限る。
    digs = sorted(int(c) for c in digits)
    n = len(digs)
    full = 0
    for d in digs:
        full |= 1 << d
    best = -1

    def finish(products):
        nonlocal best
        for order in permutations(products):
            v = int("".join(order))
            if v > best:
                best = v

    def dfs(m, src_mask, prod_mask, prod_len, products):
        if src_mask == full:
            if prod_mask == full and len(products) >= 2:
                finish(products)
            return
        if prod_mask == full:
            return
        rem = n - prod_len
        free = full & ~src_mask
        low = free & -free  # 残りの元の数字のうち最小のもの

        def grow(a_mask, a_len, top, carry, p_mask, p_low):
            # a_mask: a に使った数字、top: a の最上位の数字、carry: 繰り上がり、
            # p_mask/p_low: 決まった積の下の桁(p_low は逆順の文字列)
            if a_len > 0 and (top != 0 or a_len == 1) and (a_mask & low):
                # ここで a を確定させる: 繰り上がりが積の上の桁になる
                head = str(carry) if carry else ""
                ok = True
                pm = p_mask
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

    for d1 in digs:
        if d1 == 0:
            continue
        dfs(d1, 1 << d1, 0, 0, [])
        for d2 in digs:
            if d2 == d1:
                continue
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
