func maxProfit(n int, edges [][]int, score []int) int {
	maxMask := 1 << n
	need := make([]int, n)
	for _, e := range edges {
		need[e[1]] |= 1 << e[0]
	}
	dp := make([]int, maxMask)
	for i := range dp {
		dp[i] = -1
	}
	dp[0] = 0
	for mask := 0; mask < maxMask; mask++ {
		if dp[mask] == -1 {
			continue
		}
		pos := bits.OnesCount(uint(mask)) + 1
		for i := 0; i < n; i++ {
			if (mask>>i)&1 == 1 {
				continue
			}
			if (mask & need[i]) == need[i] {
				newMask := mask | (1 << i)
				if v := dp[mask] + score[i]*pos; v > dp[newMask] {
					dp[newMask] = v
				}
			}
		}
	}
	return dp[maxMask-1]
}
