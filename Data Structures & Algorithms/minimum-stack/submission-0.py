class MinStack:

    def __init__(self):
        self.stack = []
        self.min_list = []
        self.index = -1
    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.index >= 0 :
            self.min_list.append(min(self.min_list[self.index], val))
        else:
            self.min_list.append(val)
        self.index += 1
    def pop(self) -> None:
        self.stack.pop()
        self.min_list.pop()
        self.index -= 1

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_list[self.index]
