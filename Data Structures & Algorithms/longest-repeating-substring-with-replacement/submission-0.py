## O(26*n) 1906ms
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        final = 0
        val = ord("A")
        ops = k
        for offset in range(26):
            char = chr(val + offset)
            cnt = 0
            i = j = 0
            last_diff = 0
            res = 0
            k = ops
            while j < len(s):
                if s[j] == char:                      
                    res = max(res, j - i + 1)                  
                    j += 1                    
                    cnt += 1

                elif k > 0:
                    k -= 1
                    # last_diff = j                    
                    res = max(res, j - i + 1)
                    j += 1
                    cnt += 1

                else:
                    k -= 1
                    while k < 0:
                        if s[i] != char:
                            k += 1
                        i += 1
                    res = max(res, j - i + 1)
                    j += 1
            final = max(final, res)
        return final
    

