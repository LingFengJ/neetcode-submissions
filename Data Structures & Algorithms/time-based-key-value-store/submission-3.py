class TimeMap:

    def __init__(self):
        self.timemap = dict()

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.timemap:
            self.timemap[key] = [(timestamp, value)]
            return
        self.timemap[key].append((timestamp, value))
        
    def get(self, key: str, timestamp: int) -> str:
        if key not in self.timemap:
            return ""
        if timestamp > self.timemap[key][-1][0]: 
            #[0] as .time       
            return self.timemap[key][-1][1]
        closest = -1
        res = ""
        left = 0
        right = len(self.timemap[key])-1
        while left <= right:
            mid = (right+left)//2
            mid_time = self.timemap[key][mid][0]
            if mid_time == timestamp:
                return self.timemap[key][mid][1]
            if mid_time < timestamp:
                left = mid + 1
                if mid_time > closest:
                    closest = mid_time
                    res = self.timemap[key][mid][1]
            else:
                right = mid - 1
        return res



