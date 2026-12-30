def solve(N):
    # ふるいで φ(n) を 0 <= n < N についてまとめて求める
    phi = list(range(N))
    for p in range(2, N):
        if phi[p] == p:  # まだ手が入っていない → p は素数
            phi[p::p] = [x - x // p for x in phi[p::p]]

    best_n = None
    best_num, best_den = 0, 1  # 最小の n/φ(n) を分数で保持
    for n in range(2, N):
        f = phi[n]
        # 置換なら桁の和が等しいので、n ≡ φ(n) (mod 9) が必要
        if (n - f) % 9:
            continue
        # n/φ(n) < best_num/best_den のときだけ桁を比べる
        if best_n is not None and n * best_den >= best_num * f:
            continue
        if sorted(str(n)) == sorted(str(f)):
            best_n, best_num, best_den = n, n, f
    return best_n


def test_example():
    b = solve(1000)
    expected = 291
    assert b == expected
    b = solve(3000)
    expected = 2991
    assert b == expected
    b = solve(5000)
    expected = 4435
    assert b == expected


def test_tema():
    b = solve(10**7)
    expected = 8319823
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(10**7)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
