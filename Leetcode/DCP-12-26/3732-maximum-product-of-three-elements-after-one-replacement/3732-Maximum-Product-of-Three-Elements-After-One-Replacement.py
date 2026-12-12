class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        M = 100000
        inf = 10**18

        max1 = max2 = max3 = -inf
        min1 = min2 = inf

        for x in nums:
            if x >= max1:
                max3, max2, max1 = max2, max1, x
            elif x >= max2:
                max3, max2 = max2, x
            elif x > max3:
                max3 = x

            if x <= min1:
                min2, min1 = min1, x
            elif x < min2:
                min2 = x

        no_replace = max(max1 * max2 * max3, max1 * min1 * min2)
        best_pair_abs = max(
            abs(max1 * max2),
            abs(min1 * min2),
            abs(max1 * min1),
        )
        with_replace = best_pair_abs * M

        return max(no_replace, with_replace)