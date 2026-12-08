class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        left_sum = 0

        min_diff = float("inf")
        best_idx = 0

        for i in range(n):
            left_sum += nums[i]
            left_avg = left_sum // (i + 1)

            rem = n - i - 1
            if rem > 0:
                right_avg = (total_sum - left_sum) // rem
            else:
                right_avg = 0

            diff = abs(left_avg - right_avg)
            if diff < min_diff:
                min_diff = diff
                best_idx = i
                if min_diff == 0:
                    return best_idx

        return best_idx