class Solution:

    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 3:
            return n

        ans = 3  # With n >= 4 and at most 1 replacement, we can always get at least 3

        # Helper: given a fixed common difference `d`, find max length of an arithmetic
        # subarray with difference `d` using at most 1 replacement.
        def best_for_diff(d: int) -> int:
            # dp0: max length ending at current index with 0 replacements and diff d
            # dp1: max length ending at current index with 1 replacement and diff d
            dp0 = 1
            dp1 = 1
            best = 1

            for i in range(1, n):
                if nums[i] - nums[i - 1] == d:
                    new_dp1 = dp1 + 1
                    new_dp0 = dp0 + 1
                else:
                    # nums[i] - nums[i - 1] != d
                    # Option A: replace nums[i] with nums[i - 1] + d -> extends dp0 by 1
                    # Option B: if i >= 2 and nums[i] - nums[i - 2] == 2 * d,
                    # we can replace nums[i - 1] and continue from i - 2!
                    # Note: if i == 1, replacing nums[0] with nums[1] - d gives length 2.
                    cand_replace_cur = dp0 + 1
                    if i >= 2 and nums[i] - nums[i - 2] == 2 * d:
                        # The subarray ending at i - 2 had diff d; if it had length k,
                        # replacing i - 1 gives k + 2 (or 2 if starting fresh at i-2, i).
                        cand_replace_prev = (
                            (dp0_prev + 2) if (i - 2 == 0 or dp0_prev >= 2) else 3
                        )
                    else:
                        cand_replace_prev = 2 if i == 1 else 1

                    new_dp1 = max(cand_replace_cur, cand_replace_prev)
                    new_dp0 = 1

                dp0_prev = dp0
                dp0 = new_dp0
                dp1 = new_dp1
                best = max(best, dp0, dp1)

            return best

        # Candidate differences come from adjacent pairs or half-differences across a gap of 2
        candidates = set()
        for i in range(1, n):
            candidates.add(nums[i] - nums[i - 1])
            if i >= 2 and (nums[i] - nums[i - 2]) % 2 == 0:
                candidates.add((nums[i] - nums[i - 2]) // 2)

        for d in candidates:
            ans = max(ans, best_for_diff(d))

        return ans