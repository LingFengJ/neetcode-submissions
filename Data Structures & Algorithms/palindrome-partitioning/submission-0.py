class Solution:
    def partition(self, s: str) -> List[List[str]]:
        ans = []
    
        def is_palin(word):
            if len(word) <= 1:
                return True
            if word[0] == word[-1]:
                return is_palin(word[1:-1])
            else:
                return False
        
        def backtrack(s, i, curr):
            if i == len(s):
                # if all([is_palin(el) for el in curr]):
                ans.append(curr.copy())
                return 
            temp = ''
            for j in range(i, len(s)):
                temp += s[j]
                
                if not is_palin(temp):
                    continue
                curr.append(temp)
                backtrack(s, j+1, curr)
                curr.pop()
            return 
        backtrack(s, 0, [])
        return ans