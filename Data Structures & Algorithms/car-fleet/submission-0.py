class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pos_vel = list(zip(position, speed))
        pos_vel.sort()
        time = [(target-pos)/vel for pos, vel in pos_vel]
        stack = [time[-1]]
        res = 1
        for i in range(len(time)-2, -1, -1):
            if time[i] <= stack[-1]:
                continue
            else:
                res += 1
                stack.append(time[i])
        return res