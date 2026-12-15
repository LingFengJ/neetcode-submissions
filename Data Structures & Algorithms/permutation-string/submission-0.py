from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        len1 = len(s1)
        len2 = len(s2)
        freq = Counter(s1)

        d = defaultdict(int)
        for i in range(len2):
            curr = s2[i]
            d[curr] += 1
            if i >= len1:
                to_remove = i-len1
                d[s2[to_remove]] -= 1
                if d[s2[to_remove]] == 0:
                    del d[s2[to_remove]]
            if d == freq:
                return True
        return False

