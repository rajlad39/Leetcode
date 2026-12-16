class Solution:

    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # left[i]: length of non-decreasing subarray ending at i (no replacements)
        left = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # right[i]: length of non-decreasing subarray starting at i (no replacements)
        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left)

        for i in range(n):
            l_len = left[i - 1] if i > 0 else 0
            r_len = right[i + 1] if i + 1 < n else 0

            if i == 0 or i == n - 1 or nums[i - 1] <= nums[i + 1]:
                ans = max(ans, l_len + 1 + r_len)
            else:
                ans = max(ans, max(l_len, r_len) + 1)

        return ans