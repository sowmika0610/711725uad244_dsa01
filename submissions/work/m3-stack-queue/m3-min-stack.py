
class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, val):
        if not self.stack:
            current_min = val
        else:
            current_min = min(val, self.stack[-1][1])

        self.stack.append((val, current_min))

    def pop(self):
        self.stack.pop()

    def top(self):
        return self.stack[-1][0]

    def getMin(self):
        return self.stack[-1][1]


# Example
s = MinStack()

s.push(-2)
s.push(0)
s.push(-3)

print(s.getMin())  # -3

s.pop()

print(s.top())     # 0
print(s.getMin())  # -2
