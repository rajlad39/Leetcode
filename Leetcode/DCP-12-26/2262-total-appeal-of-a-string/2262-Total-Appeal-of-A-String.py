class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last_pos = [-1] * 26
        total = 0

        for i, ch in enumerate(s):
            idx = ord(ch) - ord('a')
            total += (i - last_pos[idx]) * (n - i)
            last_pos[idx] = i

        return total