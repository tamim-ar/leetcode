class Solution:
    def countServers(self, n, logs, x, queries):
        logs.sort(key=lambda log: log[1])
        cnt, res = [0] * (n + 1), [0] * len(queries)
        l = r = d = 0
        for t, i in sorted((v, i) for i, v in enumerate(queries)):
            while r < len(logs) and logs[r][1] <= t:
                j = logs[r][0]
                cnt[j] += 1
                if cnt[j] == 1: d += 1
                r += 1
            while l < r and logs[l][1] < t - x:
                j = logs[l][0]
                cnt[j] -= 1
                if cnt[j] == 0: d -= 1
                l += 1
            res[i] = n - d
        return res