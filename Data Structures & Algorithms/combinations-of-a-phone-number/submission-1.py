class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        ans = []
        digit_to_letters = {
            '2': 'abc',
            '3': 'def',
            '4': 'ghi',
            '5': 'jkl',
            '6': 'mno',
            '7': 'pqrs',
            '8': 'tuv',
            '9': 'wxyz',
        }
        if len(digits) == 0:
            return []
        
        def backtrack(i, curr):
            if i>=len(digits):
                ans.append(curr)
                return
            for c in digit_to_letters[digits[i]]:
                backtrack(i+1, curr+c)
            return 
        backtrack(0, "")
        return ans
