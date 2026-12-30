def solve(N):
    # 分母 d ごとの個数はオイラーのφ関数 φ(d)。篩で φ を求め、d = 2..N を合計する
    phi = list(range(N + 1))
    for p in range(2, N + 1):
        if phi[p] == p:  # まだ変化していなければ p は素数
            for k in range(p, N + 1, p):
                phi[k] -= phi[k] // p
    return sum(phi) - 1  # d = 0 と d = 1 の分(0 + 1)を除く


def test_example():
    b = solve(8)
    expected = 21
    assert b == expected


def test_tema():
    b = solve(1000000)
    expected = 303963552391
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(1000000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
