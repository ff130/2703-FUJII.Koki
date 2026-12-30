from math import factorial


def solve(n=18):
    # k 回現れる数字が m[k] 種類(k = 0..3)というパターンを列挙する
    total = 0
    for m3 in range(11):
        for m2 in range(11 - m3):
            for m1 in range(11 - m3 - m2):
                m0 = 10 - m3 - m2 - m1
                if m1 + 2 * m2 + 3 * m3 != n:
                    continue
                # どの数字が何回かの選び方 × 位置への並べ方
                choose = factorial(10) // (
                    factorial(m0) * factorial(m1) * factorial(m2) * factorial(m3)
                )
                arrange = factorial(n) // (factorial(2) ** m2 * factorial(3) ** m3)
                total += choose * arrange
    # 対称性より、先頭が 0 の列はちょうど全体の 1/10
    return total * 9 // 10


def test_example():
    for n, expected in [(4, 8991), (5, 89586), (6, 888570)]:
        b = solve(n)
        assert b == expected


def test_tema():
    b = solve(18)
    expected = 227485267000992000
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(18)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
