class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
       ans = []
       l = r = 0
       queue = deque()
       while(r < len(nums)):
        
        curr = nums[r]
        while queue and curr > queue[-1]:
            queue.pop()
        queue.append(curr)
        
        if r - l + 1 == k:
            ans.append(queue[0])
            to_pop = nums[l]
            # print("to pop is: ", to_pop, "queue[0]: ", queue[0])
            if queue[0] == to_pop:
                queue.popleft()
            l += 1
        r+=1
       return ans

