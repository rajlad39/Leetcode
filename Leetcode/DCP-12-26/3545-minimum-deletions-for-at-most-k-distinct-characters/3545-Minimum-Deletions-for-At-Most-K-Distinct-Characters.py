from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freqs = sorted(Counter(s).values())
        distinct = len(freqs)
        if distinct <= k:
            return 0
        return sum(freqs[:distinct - k])