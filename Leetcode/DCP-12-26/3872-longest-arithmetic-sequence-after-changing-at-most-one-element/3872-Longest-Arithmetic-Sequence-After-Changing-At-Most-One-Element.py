class Solution:

    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 3:
            return n

        # end_len[i]: length of arithmetic subarray ending at index i
        end_len = [1] * n
        for i in range(1, n):
            if i == 1 or nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                end_len[i] = end_len[i - 1] + 1
            else:
                end_len[i] = 2

        # start_len[i]: length of arithmetic subarray starting at index i
        start_len = [1] * n
        for i in range(n - 2, -1, -1):
            if i == n - 2 or nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                start_len[i] = start_len[i + 1] + 1
            else:
                start_len[i] = 2

        ans = max(max(end_len), min(n, 3))

        for i in range(n):
            # 1. Replace nums[i] to extend arithmetic run ending at i - 1
            if i >= 2:
                ans = max(ans, end_len[i - 1] + 1)

            # 2. Replace nums[i] to extend arithmetic run starting at i + 1
            if i + 2 < n:
                ans = max(ans, 1 + start_len[i + 1])

            # 3. Replace nums[i] to bridge left (i - 1) and right (i + 1) with common diff d
            if i > 0 and i + 1 < n and (nums[i + 1] - nums[i - 1]) % 2 == 0:
                d = (nums[i + 1] - nums[i - 1]) // 2

                if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                    l_cnt = end_len[i - 1]
                else:
                    l_cnt = 1

                if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                    r_cnt = start_len[i + 1]
                else:
                    r_cnt = 1

                ans = max(ans, l_cnt + 1 + r_cnt)

        return ans