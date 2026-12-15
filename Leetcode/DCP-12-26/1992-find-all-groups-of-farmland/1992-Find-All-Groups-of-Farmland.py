class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m = len(land)
        n = len(land[0])
        result = []

        for r in range(m):
            for c in range(n):
                if land[r][c] == 1:
                    r1, c1 = r, c

                    r2 = r1
                    while r2 + 1 < m and land[r2 + 1][c1] == 1:
                        r2 += 1

                    c2 = c1
                    while c2 + 1 < n and land[r1][c2 + 1] == 1:
                        c2 += 1

                    result.append([r1, c1, r2, c2])

                    # Mark the entire rectangular group as visited (forest)
                    for i in range(r1, r2 + 1):
                        for j in range(c1, c2 + 1):
                            land[i][j] = 0

        return result        