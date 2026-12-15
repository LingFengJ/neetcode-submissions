class MinStack:

    def __init__(self):
        self.stack = []
        self.min = None
        self.min_queue = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.min_queue:
            curr_min = self.min_queue[-1]
        else:
            curr_min = float('inf')
        if val <= curr_min:
            self.min_queue.append(val)


    def pop(self) -> None:
        popped = self.stack.pop()
        if self.min_queue:
            curr_min = self.min_queue[-1]
        else:
            curr_min = float('inf')
        if popped == curr_min:
            self.min_queue.pop()
        

    def top(self) -> int:
        if self.stack:
            return self.stack[-1]

    def getMin(self) -> int:
        if self.min_queue:
            return self.min_queue[-1]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(val)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
        
