class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        ps = [(p, s) for p, s in zip(position, speed)]
        ps.sort()
        res = 0
        time = [(target-p)/s for p,s in ps]

        for i in range(len(position)-1, -1, -1):
            if i==len(position)-1:
                res += 1
                continue
            if time[i] <= time[i+1]:
                time[i] = time[i+1] # cannot pass, merge
            else:
                res += 1
        return res
        