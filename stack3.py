
class Stack:
    def __init__(self):
        self.stack = []

    # Push element
    def push(self, data):
        self.stack.append(data)
        print(data, "Inserted")

    # Pop element
    def pop(self):
        if len(self.stack) == 0:
            print("Stack is Empty")
        else:
            print("Deleted:", self.stack.pop())

    # Peek element
    def peek(self):
        if len(self.stack) == 0:
            print("Stack is Empty")
        else:
            print("Top Element:", self.stack[-1])

    # Display stack
    def display(self):
        print("Stack:", self.stack)


# Main program
s = Stack()

s.push(10)
s.push(20)
s.push(30)

s.display()
s.peek()
s.pop()
s.display()
