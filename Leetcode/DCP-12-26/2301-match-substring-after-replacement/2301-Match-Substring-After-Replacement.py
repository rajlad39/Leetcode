class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n = len(s)
        m = len(sub)
        if m > n:
            return False

        allowed: dict[str, set[str]] = {}
        for old_ch, new_ch in mappings:
            if old_ch not in allowed:
                allowed[old_ch] = set()
            allowed[old_ch].add(new_ch)

        for start in range(n - m + 1):
            matched = True
            for j in range(m):
                c_sub = sub[j]
                c_s = s[start + j]
                if c_sub != c_s and (c_sub not in allowed or c_s not in allowed[c_sub]):
                    matched = False
                    break
            if matched:
                return True

        return False