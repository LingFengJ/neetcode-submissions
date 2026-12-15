class Solution:
    def isPalindrome(self, s: str) -> bool:
        i, j = 0, len(s)-1
        while i < j:
            if not s[i].isalnum():
                i += 1
                continue
            if not s[j].isalnum():
                j -= 1
                continue
            m = i<len(s) and j>=0 and (s[i].lower() == s[j].lower())
            if m:
                i += 1
                j -= 1
            else:
                # print(f"{i=} and {j=}")
                return False
        return True
        