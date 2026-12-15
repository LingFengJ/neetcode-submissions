class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = dict()
        bucket = [[] for _ in range(len(nums)+1)]

        for num in nums:
            freq[num] = 1 + freq.get(num, 0)

        for number, frequency in freq.items():
            bucket[frequency].append(number)
        
        res = []
        for i in range(len(bucket)-1, -1, -1):
            if bucket[i]:
                j = 0
                while len(res) < k and j < len(bucket[i]):
                    res.append(bucket[i][j])
                    j += 1
            if len(res) == k:
                return res
        return 