class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # Insert
    def insert(self, data):
        new_node = Node(data)

        if self.root is None:
            self.root = new_node
            return

        curr = self.root

        while True:
            if data < curr.data:
                if curr.left is None:
                    curr.left = new_node
                    return
                curr = curr.left

            else:
                if curr.right is None:
                    curr.right = new_node
                    return
                curr = curr.right

    # Display in ascending order
    def inorder(self, curr):
        if curr is not None:
            self.inorder(curr.left)
            print(curr.data, end=" ")
            self.inorder(curr.right)

    # Find lowest score
    def minimum(self):
        curr = self.root

        while curr.left is not None:
            curr = curr.left

        print("Lowest score:", curr.data)

    # Find highest score
    def maximum(self):
        curr = self.root

        while curr.right is not None:
            curr = curr.right

        print("Highest score:", curr.data)

    # Search
    def search(self, data):
        curr = self.root

        while curr is not None:
            if curr.data == data:
                print("Score found:", data)
                return

            elif data < curr.data:
                curr = curr.left

            else:
                curr = curr.right

        print("Score not found")

    # Count scores above 50
    def count_above_50(self, curr):
        if curr is None:
            return 0

        count = 0

        if curr.data > 50:
            count = 1

        return count + self.count_above_50(curr.left) + self.count_above_50(curr.right)

    # Average
    def total(self, curr):
        if curr is None:
            return 0

        return curr.data + self.total(curr.left) + self.total(curr.right)

    def count(self, curr):
        if curr is None:
            return 0

        return 1 + self.count(curr.left) + self.count(curr.right)

    def average(self):
        total_marks = self.total(self.root)
        total_students = self.count(self.root)

        print("Average:", total_marks / total_students)

    # Delete
    def delete(self, data):
        self.root = self.delete_node(self.root, data)

    def delete_node(self, curr, data):
        if curr is None:
            return None

        if data < curr.data:
            curr.left = self.delete_node(curr.left, data)

        elif data > curr.data:
            curr.right = self.delete_node(curr.right, data)

        else:
            if curr.left is None:
                return curr.right

            elif curr.right is None:
                return curr.left

            temp = curr.right

            while temp.left is not None:
                temp = temp.left

            curr.data = temp.data
            curr.right = self.delete_node(curr.right, temp.data)

        return curr


# Main Program

b = BST()

scores = [45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98]

for score in scores:
    b.insert(score)

print("Ascending order:")
b.inorder(b.root)

print("\n")
b.minimum()
b.maximum()

print("Students above 50:", b.count_above_50(b.root))

b.search(67)

b.delete(67)

print("After deleting 67:")
b.inorder(b.root)

print("\n")
b.average()



#bst all.... 