from collections import Counter


def solve(n):
    """和が等しいかを確かめる必要がある部分集合の対の個数を、動的計画法で返す。

    要素を小さい順に見て、B に入れる・C に入れる・使わない、のどれかに振り分ける。
    状態は (B と C の個数の差, 差が正になったことがあるか, 負になったことがあるか)。
    最後に差が 0 で、途中で正にも負にもなった振り分けだけが、確かめる必要のある対になる。
    """
    states = Counter({(0, False, False): 1})
    for _ in range(n):
        following = Counter()
        for (diff, positive, negative), ways in states.items():
            for step in (-1, 0, 1):
                d = diff + step
                following[d, positive or d > 0, negative or d < 0] += ways
        states = following
    # B と C を入れ替えた振り分けも数えているので、2 で割る
    return states[0, True, True] // 2


def test_example():
    b = solve(4)
    expected = 1
    assert b == expected

    b = solve(7)
    expected = 70
    assert b == expected


def test_tema():
    b = solve(12)
    expected = 21384
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(12)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
