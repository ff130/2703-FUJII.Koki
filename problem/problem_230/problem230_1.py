A_PI = (
    "14159265358979323846264338327950288419716939937510"
    "58209749445923078164062862089986280348253421170679"
)
B_PI = (
    "82148086513282306647093844609550582231725359408128"
    "48111745028410270193852110555964462294895493038196"
)


def solve(A, B, n):
    # lengths[i] は第 i+1 項の長さ
    lengths = [len(A), len(B)]
    while lengths[-1] < n:
        lengths.append(lengths[-2] + lengths[-1])
    k = len(lengths) - 1
    if len(A) >= n:
        k = 0
    pos = n  # 1始まりの位置
    # 第 k 項 = 第 k-2 項 + 第 k-1 項(0始まり添字)
    while k >= 2:
        if pos <= lengths[k - 2]:
            k -= 2
        else:
            pos -= lengths[k - 2]
            k -= 1
    return int((A if k == 0 else B)[pos - 1])


def tema():
    return sum(10**k * solve(A_PI, B_PI, (127 + 19 * k) * 7**k) for k in range(18))


def test_example():
    b = solve("1415926535", "8979323846", 35)
    expected = 9
    assert b == expected


def test_tema():
    b = tema()
    expected = 850481152593119296
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = tema()
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
