class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        ans = [0 for _ in range(len(temperatures))]
        # indexes = dict()
        # for t in temperatures:
        #     indexs[t] = i

        for i in range(len(temperatures)-1, -1, -1):
            curr = temperatures[i]
            if not stack:
                ans[i] = 0
                stack.append(i)
            else:
                # idx = stack[-1]
                # prev = temperatures[idx]
                while len(stack) > 0:
                    idx = stack.pop()
                    prev = temperatures[idx]
                    if prev > curr:
                        stack.append(idx) #put it back

                        ans[i] = idx - i
                        break
                stack.append(i)
        return ans