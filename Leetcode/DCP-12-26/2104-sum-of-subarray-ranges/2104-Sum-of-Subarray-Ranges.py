from typing import List


class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)

        def sum_subarray_max() -> int:
            total = 0
            stack = []  # indices of elements in strictly decreasing order
            for i in range(n + 1):
                cur = nums[i] if i < n else float('inf')
                while stack and nums[stack[-1]] <= cur:
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    right = i
                    total += nums[mid] * (mid - left) * (right - mid)
                stack.append(i)
            return total

        def sum_subarray_min() -> int:
            total = 0
            stack = []  # indices of elements in strictly increasing order
            for i in range(n + 1):
                cur = nums[i] if i < n else float('-inf')
                while stack and nums[stack[-1]] >= cur:
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    right = i
                    total += nums[mid] * (mid - left) * (right - mid)
                stack.append(i)
            return total

        return sum_subarray_max() - sum_subarray_min()