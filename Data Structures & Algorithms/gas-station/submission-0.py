class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        to_visit = len(gas) + 1
        fuel = 0
        candidates = set()
        i = 0
        while i < len(gas):
            to_visit = len(gas) + 1
            if gas[i] < cost[i]:
                i += 1
                continue
            else:
                fuel = gas[i]
                fuel -= cost[i]
                j = i + 1
                cnt = 2
                i += 1
                while cnt <= to_visit:
                    if j < len(gas):
                        idx = j
                    else:
                        idx = j - len(gas)
                    fuel += gas[idx]
                    if fuel >= cost[idx]:
                        j += 1
                        cnt += 1
                        fuel -= cost[idx]
                    else:
                        if j >= len(gas):
                            return - 1
                        else:
                            i = j
                        break
                    if cnt >= to_visit:
                        return i - 1
        return -1
                    
                


