import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        total = [(x[0]**2 + x[1]**2  , x[0], x[1]) for x in points]
        heapq.heapify(total)

        results = []
        for i in range(k):
            cur = heapq.heappop(total)
            results.append([cur[1], cur[2]])

        return results