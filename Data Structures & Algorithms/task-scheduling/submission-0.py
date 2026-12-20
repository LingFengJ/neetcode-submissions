from collections import Counter, deque
import heapq
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        res = 0
        time = 0
        stack = []

        frequencies = Counter(tasks)
        max_heap = []
        for task, fr in frequencies.items():
            heapq.heappush(max_heap, -fr)

        to_process = deque()

        while to_process or max_heap:
            time += 1
            if len(max_heap) == 0:
                time = to_process[0][0]

            while to_process and time >= to_process[0][0]:
                newTime, newFreq = to_process.popleft()
                heapq.heappush(max_heap, -newFreq)
            
            freq = -heapq.heappop(max_heap)
            freq -= 1
            if freq > 0:
                to_process.append((time+n+1, freq))
        return time
            
            
            



        