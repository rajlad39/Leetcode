import math


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        upper = 2 * 10**9

        def bounded_lcm(x: int, y: int) -> int:
            g = math.gcd(x, y)
            val = (x // g) * y
            return val if val <= upper + 1 else upper + 1

        lcm_ab = bounded_lcm(a, b)
        lcm_ac = bounded_lcm(a, c)
        lcm_bc = bounded_lcm(b, c)
        lcm_abc = bounded_lcm(lcm_ab, c)

        def count_ugly(x: int) -> int:
            return (
                x // a
                + x // b
                + x // c
                - x // lcm_ab
                - x // lcm_ac
                - x // lcm_bc
                + x // lcm_abc
            )

        low, high = 1, upper
        while low < high:
            mid = low + (high - low) // 2
            if count_ugly(mid) >= n:
                high = mid
            else:
                low = mid + 1

        return low