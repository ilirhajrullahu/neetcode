from collections import deque
class MyStack:

    def __init__(self):
        self.internal_queue = deque()

    def push(self, x: int) -> None:
        self.internal_queue.append(x)

    def pop(self) -> int:
        return self.internal_queue.pop()

    def top(self) -> int:
        return self.internal_queue[len(self.internal_queue) - 1]

    def empty(self) -> bool:
        if len(self.internal_queue) == 0:
            return True
        return False    
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()