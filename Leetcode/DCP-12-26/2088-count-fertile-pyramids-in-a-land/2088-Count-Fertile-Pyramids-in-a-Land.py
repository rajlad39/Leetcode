class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        # Compute arm[i][j] = min(consecutive 1s to left, consecutive 1s to right)
        arm = [[0] * n for _ in range(m)]

        for i in range(m):
            left = [0] * n
            run = 0
            for j in range(n):
                run = run + 1 if grid[i][j] == 1 else 0
                left[j] = run

            right = [0] * n
            run = 0
            for j in range(n - 1, -1, -1):
                run = run + 1 if grid[i][j] == 1 else 0
                right[j] = run

            for j in range(n):
                if grid[i][j] == 1:
                    arm[i][j] = min(left[j], right[j])

        total_plots = 0

        for r in range(m):
            for c in range(n):
                if grid[r][c] == 0:
                    continue

                # 1. Pyramidal plots with apex at (r, c) (expanding downward)
                k = 0
                while r + k < m and arm[r + k][c] >= k + 1:
                    k += 1
                if k >= 2:
                    total_plots += k - 1

                # 2. Inverse pyramidal plots with apex at (r, c) (expanding upward)
                k = 0
                while r - k >= 0 and arm[r - k][c] >= k + 1:
                    k += 1
                if k >= 2:
                    total_plots += k - 1

        return total_plots