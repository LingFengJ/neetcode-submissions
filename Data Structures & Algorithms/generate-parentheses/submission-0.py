class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ans = []
        stack = []
        def backtrack(stack, left, right):
            if left==n and right == n:
                ans.append(''.join(stack))
                return 
            else:
                if left < n:
                    stack.append('(')
                    backtrack(stack, left+1, right)
                    stack.pop()
                if right < n:
                    if right < left:
                        stack.append(')')
                        backtrack(stack, left, right + 1)
                        stack.pop()
        backtrack(stack, 0, 0)
        return ans