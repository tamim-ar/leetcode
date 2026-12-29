function maxProfit(n: number, edges: number[][], score: number[]): number {
    const maxMask = 1 << n;
    const need = new Int32Array(n);
    for (const [u, v] of edges) {
        need[v] |= 1 << u;
    }
    const dp = new Int32Array(maxMask);
    dp.fill(-1);
    dp[0] = 0;
    for (let mask = 0; mask < maxMask; ++mask) {
        if (dp[mask] === -1) {
            continue;
        }
        let pos = 1;
        for (let x = mask; x > 0; x &= x - 1) {
            ++pos;
        }
        for (let i = 0; i < n; ++i) {
            if ((mask >> i) & 1) {
                continue;
            }
            if ((mask & need[i]) === need[i]) {
                const newMask = mask | (1 << i);
                const val = dp[mask] + score[i] * pos;
                if (val > dp[newMask]) {
                    dp[newMask] = val;
                }
            }
        }
    }
    return dp[maxMask - 1];
}
