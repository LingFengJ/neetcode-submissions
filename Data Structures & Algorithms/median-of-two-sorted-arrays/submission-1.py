class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums2) > len(nums1):
            nums1, nums2 = nums2, nums1
        n, m = len(nums1), len(nums2)
        half = (n+m)//2
        is_even = (n+m)%2==0
        l, r = 0, m-1
        middle = (l+r)//2
        half_one = half - middle - 1 - int(is_even)
        while True:
            first_right_B = nums2[middle+1] if middle+1 < m else float("inf")
            first_right_A = nums1[half_one+1] if half_one + 1 < n else float("inf")
            last_left_B = nums2[middle] if middle >= 0 else -float("inf")
            last_left_A = nums1[half_one] if half_one >= 0 else -float("inf")
            # print("middle is: ", middle)
            # print("half is: ", half)
            # print("half_one is: ", half_one)
            # print("first of right partition of A: ", first_right_A)
            # print("first of right partition of B: ", first_right_B)
            # print("last of left partition of A: ", last_left_A)  
            # print("last of left partition of B: ", last_left_B)
            if last_left_B <= first_right_A and \
                last_left_A <= first_right_B:
                if is_even:
                    return (max(last_left_A, last_left_B) + min(first_right_A, first_right_B))/2
                else:
                    return max(last_left_A, last_left_B)
            elif last_left_B > first_right_A:
                r = middle - 1
            elif last_left_A > first_right_B:
                l = middle + 1
            else:
                pass
            middle = (l+r)//2
            half_one = half - middle - 1 - int(is_even)
            