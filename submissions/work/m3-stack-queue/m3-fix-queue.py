
from collections import deque

students = deque(["Asha", "Ravi", "Meena"])

while students:
    student = students.popleft()
    print("Serving", student)
