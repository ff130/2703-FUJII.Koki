def solve(k):
    """桁の並べ替えで得られる立方数がちょうど k 個ある、最小の立方数を返す。

    桁数が同じ立方数だけを1つの区切りとして、並べ替えた桁の文字列ごとに
    「個数」と「最小の立方数」を記録する。区切りを数え終えてから
    個数がちょうど k のものを探すので、k より多い組を誤って選ばない。
    先頭が 0 になる並べ替えは桁数が変わるため、同じ桁数の中だけで数えれば除外される。
    """
    n = 1
    digits = 1
    while True:
        count = {}
        smallest = {}
        upper = 10 ** digits
        while (c := n ** 3) < upper:
            key = "".join(sorted(str(c)))
            if key in count:
                count[key] += 1
            else:
                count[key] = 1
                smallest[key] = c
            n += 1
        found = [smallest[key] for key, v in count.items() if v == k]
        if found:
            return min(found)
        digits += 1


def test_example():
    b = solve(3)
    expected = 41063625
    assert b == expected


def test_tema():
    b = solve(5)
    expected = 127035954683
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(5)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
