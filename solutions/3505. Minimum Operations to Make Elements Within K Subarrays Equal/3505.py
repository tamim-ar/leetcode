class Solution:
    def minOperations(self, nums: List[int], x: int, k: int) -> int:
        n = len(nums)
        vals = sorted(set(nums))
        m = len(vals)
        ranks = {v: i + 1 for i, v in enumerate(vals)}
        ctn, sums = [0] * (m + 1), [0] * (m + 1)
        def update(v, d):
            i = ranks[v]
            while i <= m:
                ctn[i] += d
                sums[i] += v * d
                i += i & -i
        costs, tot = [], 0
        for i, v in enumerate(nums):
            update(v, 1); tot += v
            if i >= x: update(nums[i - x], -1); tot -= nums[i - x]
            if i < x - 1: continue
            p = c = s = 0
            st = 1 << (m.bit_length() - 1)
            while st:
                j = p + st
                if j <= m and c + ctn[j] < (x + 1) // 2: 
                    p = j
                    c += ctn[j]
                    s += sums[j]
                st >>= 1
            costs.append(tot - 2 * s + vals[p] * (2 * c - x))
        dp = [0] * (n - k * x + 1)
        for i in range(k):
            res = 10 ** 30
            for s in range(len(dp)):
                res = min(res, dp[s] + costs[i * x + s])
                dp[s] = res
        return res