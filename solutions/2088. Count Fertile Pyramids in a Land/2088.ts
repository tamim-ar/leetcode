function countPyramids(grid: number[][]): number {
    const m = grid.length;
    const n = grid[0].length;
    const f: number[][] = Array.from({ length: m }, () => new Array(n).fill(0));
    let ans = 0;
    for (let i = m - 1; i >= 0; --i) {
        for (let j = 0; j < n; ++j) {
            if (grid[i][j] === 0) {
                f[i][j] = -1;
            } else if (i === m - 1 || j === 0 || j === n - 1) {
                f[i][j] = 0;
            } else {
                f[i][j] = Math.min(f[i + 1][j - 1], f[i + 1][j], f[i + 1][j + 1]) + 1;
                ans += f[i][j];
            }
        }
    }
    for (let i = 0; i < m; ++i) {
        for (let j = 0; j < n; ++j) {
            if (grid[i][j] === 0) {
                f[i][j] = -1;
            } else if (i === 0 || j === 0 || j === n - 1) {
                f[i][j] = 0;
            } else {
                f[i][j] = Math.min(f[i - 1][j - 1], f[i - 1][j], f[i - 1][j + 1]) + 1;
                ans += f[i][j];
            }
        }
    }
    return ans;
}
