def solve(h, t):
    """先頭 h 桁に 1..h、末尾 t 桁に 1..t をすべて含む最初のフィボナッチ数の番号を返す。"""
    head_digits = set("123456789"[:h])
    tail_digits = set("123456789"[:t])
    mod = 10 ** t
    # 先頭側は上位約 40 桁だけを保持する。切り捨ての相対誤差は 1 項あたり
    # 10^-39 程度なので、数十万項を進めても先頭 9 桁には実質的に影響しない。
    limit = 10 ** 40

    k = 1
    tail, next_tail = 1 % mod, 1 % mod
    head, next_head = 1, 1
    while True:
        # 軽い末尾の判定を先に行い、通ったときだけ先頭を調べる
        if t == 0 or set(str(tail)) == tail_digits:
            if set(str(head)[:h]) == head_digits:
                return k
        tail, next_tail = next_tail, (tail + next_tail) % mod
        head, next_head = next_head, head + next_head
        if next_head >= limit:
            head //= 10
            next_head //= 10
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
