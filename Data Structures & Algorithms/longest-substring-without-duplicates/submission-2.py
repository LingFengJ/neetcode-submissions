class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()
        res = 0
        i, j = 0,0
        cnt = 0
        for j in range(len(s)):
            curr = s[j]
            if s[j] not in window:
                res = max(res, j-i+1)
                # print(s[j], j-i+1)
                window.add(s[j])
            else:
                while i < j:
                    if s[i] != s[j]:
                        window.remove(s[i])
                        i += 1
                    else:
                        i += 1
                        break
        return res
        
                