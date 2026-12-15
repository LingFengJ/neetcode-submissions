class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []
        for i, el in enumerate(temperatures):
            if not stack:
                stack.append((i, el))
                continue
            while stack and el > stack[-1][1]:
                j, temp = stack.pop()
                res[j] = i - j
            stack.append((i, el))
        return res