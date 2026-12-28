class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Apply coverage of existing working bulbs
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        cover = [0] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            cover[i] = cur

        added = 0
        i = 0
        while i < n:
            if cover[i] > 0:
                i += 1
            else:
                added += 1
                # Place bulb at min(n - 1, i + 1), covering up to i + 2
                i += 3

        return added