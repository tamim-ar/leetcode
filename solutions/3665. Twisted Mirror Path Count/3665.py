class Solution:
    def uniquePaths(self, grid: List[List[int]]) -> int:
        M = 10 ** 9 + 7
        d = [1] + [0] * (len(grid[0]) - 1)
        for r in grid:
            res = 0
            for j, x in enumerate(r):
                if x: res, d[j] = d[j], res
                else: res = d[j] = (res + d[j]) % M
        return res