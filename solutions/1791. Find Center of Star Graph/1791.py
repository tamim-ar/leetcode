class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        n = len(edges)
        d = defaultdict(int)
        # iterate each edge and count the degree
        for edge in edges:
            d[edge[0]] += 1
            d[edge[1]] += 1
        # search for the center node
        for k, v in d.items():
            if v == n:
                return k
        # based on the constraints,
        # it won't reach here
        return -1