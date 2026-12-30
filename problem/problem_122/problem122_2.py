def solve(k):
    """n^k を求めるのに必要最低限な掛け算の回数 m(k) を返す。"""
    if k == 1:
        return 0

    exponents = [1]

    def search(rest):
        """exponents に、あと rest 回の掛け算を加えて k を作れるかを返す。"""
        if rest == 1:
            return any(k - a in exponents for a in exponents)

        largest = exponents[-1]
        # 残りをすべて2倍にしたときの上限。k が奇数なら、最後の掛け算は
        # 異なる2つの値の積なので、最後だけは 1.5 倍が上限になる
        if k % 2 == 0:
            upper = largest * 2**rest
        else:
            upper = largest * 3 * 2 ** (rest - 2)
        if upper < k:
            return False

        # 指数は小さい順に作るとしてよいので、largest より大きい和だけを試す
        sums = {
            a + b
            for i, a in enumerate(exponents)
            for b in exponents[i:]
            if largest < a + b < k
        }
        for e in sorted(sums, reverse=True):
            exponents.append(e)
            found = search(rest - 1)
            exponents.pop()
            if found:
                return True
        return False

    # 2^count < k となる回数では届かないので、届きうる最小の回数から始める
    count = (k - 1).bit_length()
    while not search(count):
        count += 1
    return count


def test_example():
    b = solve(15)
    expected = 5
    assert b == expected


def test_tema():
    b = sum(solve(k) for k in range(1, 201))
    expected = 1582
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = sum(solve(k) for k in range(1, 201))
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
