

class Node:
    def __init__(self, pid, name, priority):
        self.pid = pid
        self.name = name
        self.priority = priority
        self.next = None


class PriorityQueue:
    def __init__(self):
        self.front = None

    # Add patient according to priority
    def enqueue(self, pid, name, priority):
        new_node = Node(pid, name, priority)

        if self.front is None or priority < self.front.priority:
            new_node.next = self.front
            self.front = new_node
        else:
            curr = self.front

            while curr.next is not None and curr.next.priority <= priority:
                curr = curr.next

            new_node.next = curr.next
            curr.next = new_node

        print("Patient added:", name)

    # Display next patient
    def display_next(self):
        if self.front is None:
            print("Queue is empty")
        else:
            print("Next patient:")
            print("ID:", self.front.pid)
            print("Name:", self.front.name)
            print("Priority:", self.front.priority)

    # Remove treated patient
    def dequeue(self):
        if self.front is None:
            print("Queue is empty")
        else:
            print("Treated patient:", self.front.name)
            self.front = self.front.next

    # Display all patients
    def display_all(self):
        if self.front is None:
            print("Queue is empty")
            return

        curr = self.front

        while curr is not None:
            print(curr.pid, curr.name, curr.priority)
            curr = curr.next


# Main Program

q = PriorityQueue()

# Add patients
q.enqueue(101, "Rahul", 3)
q.enqueue(102, "Amit", 1)
q.enqueue(103, "Sneha", 2)
q.enqueue(104, "Raj", 1)

print("\nAll patients:")
q.display_all()

print("\nNext patient:")
q.display_next()

print("\nAfter treatment:")
q.dequeue()

print("\nRemaining patients:")
q.display_all()