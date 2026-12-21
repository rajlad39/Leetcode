from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        def get_lengths(s: str, idx: int):
            """Yield (next_idx, possible_numeric_values) for consecutive digits."""
            val = 0
            k = idx
            while k < len(s) and s[k].isdigit():
                val = val * 10 + int(s[k])
                k += 1
                yield k, val

        @lru_cache(None)
        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n and j == m:
                return diff == 0

            # Case 1: s1 has surplus characters -> consume them against s2
            if diff > 0:
                if j < m and s2[j].isdigit():
                    for nj, val in get_lengths(s2, j):
                        if dfs(i, nj, diff - val):
                            return True
                    return False
                if j < m:  # s2[j] is a letter
                    return dfs(i, j + 1, diff - 1)
                return False

            # Case 2: s2 has surplus characters -> consume them against s1
            if diff < 0:
                if i < n and s1[i].isdigit():
                    for ni, val in get_lengths(s1, i):
                        if dfs(ni, j, diff + val):
                            return True
                    return False
                if i < n:  # s1[i] is a letter
                    return dfs(i + 1, j, diff + 1)
                return False

            # Case 3: diff == 0 (aligned)
            if i < n and s1[i].isdigit():
                for ni, val in get_lengths(s1, i):
                    if dfs(ni, j, diff + val):
                        return True
                return False

            if j < m and s2[j].isdigit():
                for nj, val in get_lengths(s2, j):
                    if dfs(i, nj, diff - val):
                        return True
                return False

            if i < n and j < m and s1[i] == s2[j]:
                return dfs(i + 1, j + 1, 0)

            return False

        return dfs(0, 0, 0)