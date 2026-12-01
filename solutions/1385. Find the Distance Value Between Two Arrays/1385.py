class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        return sum(
            all(abs(v1 - v2) > d for v2 in arr2)
            for v1 in arr1
        )