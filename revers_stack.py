stack = [10, 20, 30, 40, 50]
temp = []

while stack:
    temp.append(stack.pop())

stack = temp

print("Reversed Stack:", stack)