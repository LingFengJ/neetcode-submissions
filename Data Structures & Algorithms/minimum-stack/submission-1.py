class MinStack:

    def __init__(self):
        self.d = dict()
        self.min_stack = []
        self.stack = []
        self.minimum = float("inf")

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)

    def pop(self) -> None:
        el = self.stack.pop()
        if el == self.min_stack[-1]:
            self.min_stack.pop()
        return el

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]
