def solve(h, t):
    """先頭 h 桁に 1..h、末尾 t 桁に 1..t をすべて含む最初のフィボナッチ数の番号を返す。"""
    head_digits = set("123456789"[:h])
    tail_digits = set("123456789"[:t])
    mod = 10 ** t
    limit = 10 ** 40

    k = 1
    tail, next_tail = 1 % mod, 1 % mod
    # 先頭側は、真の値(を 10 のべきで割ったもの)を下限 low と上限 high で挟む
    low, next_low = 1, 1
    high, next_high = 1, 1
    while True:
        if t == 0 or set(str(tail)) == tail_digits:
            head = str(low)[:h]
            # 下限と上限で先頭 h 桁が同じなら、真の値の先頭 h 桁も同じ
            if head != str(high)[:h]:
                raise ArithmeticError(f"F_{k} の先頭の桁が確定しない")
            if set(head) == head_digits:
                return k
        tail, next_tail = next_tail, (tail + next_tail) % mod
        low, next_low = next_low, low + next_low
        high, next_high = next_high, high + next_high
        if next_low >= limit:
            # 下限は切り捨て、上限は切り上げる
            low //= 10
            next_low //= 10
            high = high // 10 + 1
            next_high = next_high // 10 + 1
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
