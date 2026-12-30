class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        cnt = Counter(arr)
        res = [s for s in arr if cnt[s] == 1]
        return res[k - 1] if k <= len(res) else ""