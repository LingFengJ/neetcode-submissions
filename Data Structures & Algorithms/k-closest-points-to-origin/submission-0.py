import heapq
class Solution:

    def sq_distance(self, p1):
        x, y = p1
        return x**2 + y**2
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        max_heap = []
        for point in points:
            sqd = self.sq_distance(point)
            if len(max_heap) >= k:
                curr_max, _ = max_heap[0]
                if sqd < -curr_max:
                    heapq.heappop(max_heap)
                    heapq.heappush(max_heap, (-sqd, point))
            else:
                heapq.heappush(max_heap, (-sqd, point))
        return [el[1] for el in max_heap]
