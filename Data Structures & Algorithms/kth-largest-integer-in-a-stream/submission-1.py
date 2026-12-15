from heapq import heapify, heappop, heappush
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.nums = nums
        self.nums.sort()
        self.heap = self.nums[-k:]
        heapify(self.heap)
    def add(self, val: int) -> int:
        # i = bisect_left(self.nums, val)
        # self.nums.insert(i, val)
        # if self.k < len(self.nums):
        #     return self.nums[len(self.nums) - self.k - 1]
        if len(self.heap) >= self.k and val < self.heap[0]:
            return self.heap[0]
        else:
            if len(self.heap) >= self.k:
                heappop(self.heap)
            heappush(self.heap, val)
            return self.heap[0]


# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)