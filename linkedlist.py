
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SLL:
    def __init__(self):
        self.head = None

    # 1. Insert at beginning
    def insert_begin(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        print("Node inserted")

    # 2. Insert at end
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next:
            temp = temp.next

        temp.next = new_node
        print("Node inserted")

    # 3. Insert at specific position (1-based)
    def insert_position(self, data, position):
        new_node = Node(data)

        if position < 1:
            print("Invalid position")
            return

        if position == 1:
            new_node.next = self.head
            self.head = new_node
            return

        temp = self.head

        for i in range(position - 2):
            if temp is None:
                print("Invalid position")
                return
            temp = temp.next

        if temp is None:
            print("Invalid position")
            return

        new_node.next = temp.next
        temp.next = new_node
        print("Node inserted")

    # 4. Delete from beginning
    def delete_begin(self):
        if self.head is None:
            print("List is empty")
            return

        self.head = self.head.next
        print("Node deleted")

    # 5. Delete from end
    def delete_end(self):
        if self.head is None:
            print("List is empty")
            return

        if self.head.next is None:
            self.head = None
            return

        temp = self.head

        while temp.next.next:
            temp = temp.next

        temp.next = None
        print("Node deleted")

    # 6. Delete by value
    def delete_value(self, value):
        if self.head is None:
            print("List is empty")
            return

        if self.head.data == value:
            self.head = self.head.next
            print("Node deleted")
            return

        temp = self.head

        while temp.next:
            if temp.next.data == value:
                temp.next = temp.next.next
                print("Node deleted")
                return
            temp = temp.next

        print("Value not found")

    # 7. Search element
    def search(self, value):
        temp = self.head
        position = 1

        while temp:
            if temp.data == value:
                print("Element found at position", position)
                return
            temp = temp.next
            position += 1

        print("Element not found")

    # 8. Reverse linked list
    def reverse(self):
        prev = None
        current = self.head

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.head = prev
        print("List reversed")

    # 9. Count nodes
    def count(self):
        temp = self.head
        total = 0

        while temp:
            total += 1
            temp = temp.next

        print("Total nodes:", total)

    # 10. Display linked list
    def display(self):
        temp = self.head

        if temp is None:
            print("List is empty")
            return

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")

    # 11. Delete negative values
    def delete_negative(self):
        while self.head and self.head.data < 0:
            self.head = self.head.next

        temp = self.head

        while temp and temp.next:
            if temp.next.data < 0:
                temp.next = temp.next.next
            else:
                temp = temp.next

        print("Negative values deleted")


# Main program
s = SLL()

while True:
    print("\n--- LINKED LIST MENU ---")
    print("1. Insert Beginning")
    print("2. Insert End")
    print("3. Insert Position")
    print("4. Delete Beginning")
    print("5. Delete End")
    print("6. Delete By Value")
    print("7. Search")
    print("8. Reverse")
    print("9. Count")
    print("10. Display")
    print("11. Delete Negative Values")
    print("12. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = int(input("Enter value: "))
        s.insert_begin(data)

    elif choice == 2:
        data = int(input("Enter value: "))
        s.insert_end(data)

    elif choice == 3:
        data = int(input("Enter value: "))
        position = int(input("Enter position: "))
        s.insert_position(data, position)

    elif choice == 4:
        s.delete_begin()

    elif choice == 5:
        s.delete_end()

    elif choice == 6:
        value = int(input("Enter value to delete: "))
        s.delete_value(value)

    elif choice == 7:
        value = int(input("Enter value to search: "))
        s.search(value)

    elif choice == 8:
        s.reverse()

    elif choice == 9:
        s.count()

    elif choice == 10:
        s.display()

    elif choice == 11:
        s.delete_negative()

    elif choice == 12:
        print("Program ended")
        break

    else:
        print("Invalid choice")
