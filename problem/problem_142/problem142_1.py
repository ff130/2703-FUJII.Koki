from math import isqrt


def is_square(v):
    if v <= 0:
        return False
    r = isqrt(v)
    return r * r == v


def solve(N=2000000):
    # x+y = a^2 = c^2 + f^2 = d^2 + e^2 (c^2=x+z, f^2=y-z, d^2=x-z, e^2=y+z)
    # x-y = b^2 = c^2 - e^2 = c^2 + d^2 - a^2
    best = 0
    for a in range(1, isqrt(N) + 1):
        a2 = a * a
        if a2 >= N:
            break
        legs = [c for c in range(1, a) if is_square(a2 - c * c)]
        for i, c in enumerate(legs):
            c2 = c * c
            for d in legs[:i]:
                b2 = c2 + d * d - a2
                if not is_square(b2) or (a2 + b2) % 2:
                    continue
                x = (a2 + b2) // 2
                y = (a2 - b2) // 2
                z = c2 - x
                if not (x > y > z > 0):
                    continue
                s = x + y + z
                if s > N or (best and s >= best):
                    continue
                if all(is_square(v) for v in (x + y, x - y, x + z, x - z, y + z, y - z)):
                    best = s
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
