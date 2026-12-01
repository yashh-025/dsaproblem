
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        print("Ticket booked:", data)

    def pop(self):
        if self.top is None:
            print("Stack is empty")
        else:
            print("Cancelled ticket:", self.top.data)
            self.top = self.top.next

    def display(self):
        if self.top is None:
            print("No tickets")
            return

        curr = self.top
        while curr is not None:
            print(curr.data, end=" ")
            curr = curr.next
        print()

    def search(self, ticket_id):
        curr = self.top

        while curr is not None:
            if curr.data == ticket_id:
                print("Ticket found:", ticket_id)
                return
            curr = curr.next

        print("Ticket not found")

    def count(self):
        curr = self.top
        total = 0

        while curr is not None:
            total += 1
            curr = curr.next

        print("Total tickets:", total)
    def peek(self):
        if self.top is None:
            print("Stack is empty")
        else:
            print("Top element:",self.top.data)

# Main Program

s = Stack()

# Book tickets
s.push(101)
s.push(102)
s.push(103)
s.push(104)

print("\nAll tickets:")
s.display()

s.peek()
# Cancel latest ticket
s.pop()

print("\nAfter cancellation:")
s.display()

# Search ticket
s.search(103)

# Count tickets
s.count()