class Solution:
    ### facebook, my solution (knowing it is a sliding window, 15ms, beats 82.31%)
    def lengthOfLongestSubstring(self, s: str) -> int:
        ans = 0
        i, j = 0, 0
        d = defaultdict(int)     
        
        if len(s) == 0:
            return 0
        i = 0
        d[s[0]] = 1
        ans = 1
        for j in range(1, len(s)):                
            if d[s[j]] == 0 and s[j] != s[i]:
                d[s[j]] += 1 
                ans = max(ans, j - i + 1)
            else:
                d[s[j]] += 1
                while d[s[j]] > 1:                    
                    d[s[i]] -= 1 
                    i += 1
            # print(f"char: {s[j]} with j:{j} and i:{i}, d: {d}")                
        return ans
        