class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = nums1, nums2
        if len(A) > len(B):
            A, B = B, A
        len1, len2 = len(A), len(B)
        n = len1 + len2
        half = n//2
        l, r = 0,len(A)-1
        lastAleft = 0 ## last element of left partition of A
        firstAright = 0 # first element of second partition of A
        lastBleft, firstBright = 0, 0
        while True:
            i = (l+r)//2
            j = half - i - 1 - 1
            lastAleft = A[i] if i >= 0 else float("-infinity")
            firstAright = A[i+1] if i+1 < len1 else float("inf")

            lastBleft = B[j] if j >= 0 else float("-inf")
            firstBright = B[j+1] if j + 1 < len2 else float("inf")
        
            if lastAleft <= firstBright and lastBleft <= firstAright:
                ### the partition is correct
                return min(firstAright, firstBright) if n%2 else \
                    (max(lastAleft, lastBleft)+min(firstAright, firstBright))/2
            elif lastAleft > firstBright:
                r = i - 1
            else:
                l = i + 1
            

[1,6,8]
[4,9,11]

