def solve(N):
    # a^2 + b^2 - c^2 = -1 の解を、二次形式を保つ Berggren 行列の木で生成する
    # 根は (2, 2, 3)。a == b のとき行列 A と C の子は (a, b) を入れ替えた同じ三角形になるので C を省く
    if 2 + 2 + 3 > N:
        return 0
    count = 0
    stack = [(2, 2, 3)]
    pop = stack.pop
    push = stack.append
    while stack:
        a, b, c = pop()
        count += 1
        # A
        x, y, z = a - 2 * b + 2 * c, 2 * a - b + 2 * c, 2 * a - 2 * b + 3 * c
        if x + y + z <= N:
            push((x, y, z))
        # B
        x, y, z = a + 2 * b + 2 * c, 2 * a + b + 2 * c, 2 * a + 2 * b + 3 * c
        if x + y + z <= N:
            push((x, y, z))
        # C
        if a != b:
            x, y, z = -a + 2 * b + 2 * c, -2 * a + b + 2 * c, -2 * a + 2 * b + 3 * c
            if x + y + z <= N:
                push((x, y, z))
    return count


def brute(N):
    # 小さい N での確認用の総当たり
    from math import isqrt

    cnt = 0
    for a in range(1, N // 3 + 1):
        for b in range(a, (N - a) // 2 + 1):
            s = a * a + b * b + 1
            c = isqrt(s)
            if c * c == s and a + b + c <= N and a + b > c:
                cnt += 1
    return cnt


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
