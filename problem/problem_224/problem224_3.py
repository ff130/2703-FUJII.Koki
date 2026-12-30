def solve(N):
    # a^2 + b^2 - c^2 = -1 の正の整数解を、この二次形式を保つ Berggren 行列 A, B, C で
    # 根 (2, 2, 3) から木として生成し、周の長さが N 以下の節点を数える。
    # a == b の節点では A と C の子が (a, b) を入れ替えただけになるため、C を省く。
    if N < 7:
        return 0
    count = 0
    stack = [(2, 2, 3)]
    pop = stack.pop
    push = stack.append
    while stack:
        a, b, c = pop()
        count += 1
        # 行列 A
        x = a - 2 * b + 2 * c
        y = 2 * a - b + 2 * c
        z = 2 * a - 2 * b + 3 * c
        if x + y + z <= N:
            push((x, y, z))
        # 行列 B
        x = a + 2 * b + 2 * c
        y = 2 * a + b + 2 * c
        z = 2 * a + 2 * b + 3 * c
        if x + y + z <= N:
            push((x, y, z))
        # 行列 C
        if a != b:
            x = -a + 2 * b + 2 * c
            y = -2 * a + b + 2 * c
            z = -2 * a + 2 * b + 3 * c
            if x + y + z <= N:
                push((x, y, z))
    return count


def test_example():
    for n, expected in [(100, 6), (1000, 55), (10000, 543)]:
        b = solve(n)
        assert b == expected


def test_tema():
    b = solve(75000000)
    expected = 4137330
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(75000000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
