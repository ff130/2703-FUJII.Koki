def solve(n):
    numbers = range(1, n + 1)
    square_of_sum = sum(numbers) ** 2
    sum_of_squares = sum(k * k for k in numbers)
    return square_of_sum - sum_of_squares


def test_example():
    b = solve(10)
    expected = 2640
    assert b == expected


def test_tema():
    b = solve(100)
    expected = 25164150
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(100)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
