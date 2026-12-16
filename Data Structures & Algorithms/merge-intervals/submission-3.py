class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        stack = []
        intervals.sort()

        for interval in intervals:
            if not stack:
                stack.append(interval)
                continue
            last_start, last_end = stack[-1]
            start, end = interval
            if start <= last_end and end >= last_end:
                stack.pop()
                stack.append([last_start, end])
            elif end > last_end:
                stack.append([start, end])
            else:
                continue
        return stack
