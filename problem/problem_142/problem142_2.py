from math import isqrt


def is_square(v):
    if v <= 0:
        return False
    r = isqrt(v)
    return r * r == v


def solve(N=2000000):
    # 置き方: x+y=a^2, x-y=b^2, x+z=c^2, x-z=d^2, y+z=e^2, y-z=f^2
    # a^2 = c^2 + f^2 = d^2 + e^2, b^2 = c^2 + d^2 - a^2
    best = 0
    a = 1
    while a * a < N:
        a2 = a * a
        cands = [c for c in range(1, a) if is_square(a2 - c * c)]
        for i in range(len(cands)):
            c2 = cands[i] * cands[i]
            for j in range(i):
                b2 = c2 + cands[j] * cands[j] - a2
                if (a2 + b2) % 2 or not is_square(b2):
                    continue
                x = (a2 + b2) // 2
                y = a2 - x
                z = c2 - x
                if not (x > y > z > 0):
                    continue
                total = x + y + z
                if total > N or (best and total >= best):
                    continue
                vals = (x + y, x - y, x + z, x - z, y + z, y - z)
                if all(is_square(v) for v in vals):
                    best = total
        a += 1
    return best


def test_example():
    b = solve(3000)
    expected = 0
    assert b == expected
    b = solve(1006192)
    expected = 0
    assert b == expected
    b = solve(1006193)
    expected = 1006193
    assert b == expected


def test_tema():
    b = solve(2000000)
    expected = 1006193
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(2000000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
