from decimal import Context, Decimal

CTX = Context(prec=60)
SQRT5 = CTX.sqrt(Decimal(5))
PHI = CTX.divide(CTX.add(Decimal(1), SQRT5), Decimal(2))


def leading_digits(k, h):
    """F_k の先頭 h 桁(F_k が h 桁未満なら全体)を文字列で返す。"""
    # F_k は phi^k / sqrt(5) に最も近い整数
    x = CTX.divide(CTX.power(PHI, k), SQRT5)
    if x.adjusted() < 40:
        # 小さい項は整数に丸めて、正確な値にする
        return str(int(CTX.add(x, Decimal("0.5"))))[:h]
    return "".join(map(str, x.as_tuple().digits[:h]))


def solve(h, t):
    """先頭 h 桁に 1..h、末尾 t 桁に 1..t をすべて含む最初のフィボナッチ数の番号を返す。"""
    head_digits = set("123456789"[:h])
    tail_digits = set("123456789"[:t])
    mod = 10 ** t

    k = 1
    tail, next_tail = 1 % mod, 1 % mod
    while True:
        # 末尾の条件を満たした項だけ、先頭の桁を計算する
        if t == 0 or set(str(tail)) == tail_digits:
            if set(leading_digits(k, h)) == head_digits:
                return k
        tail, next_tail = next_tail, (tail + next_tail) % mod
        k += 1


def test_example():
    b = solve(0, 9)
    expected = 541
    assert b == expected

    b = solve(9, 0)
    expected = 2749
    assert b == expected


def test_tema():
    b = solve(9, 9)
    expected = 329468
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(9, 9)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
