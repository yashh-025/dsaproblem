class Node:
    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # Insert
    def insert(self, emp_id, name):
        new_node = Node(emp_id, name)

        if self.root is None:
            self.root = new_node
            return

        curr = self.root

        while True:
            if emp_id < curr.emp_id:
                if curr.left is None:
                    curr.left = new_node
                    return
                curr = curr.left

            else:
                if curr.right is None:
                    curr.right = new_node
                    return
                curr = curr.right

    # Inorder
    def inorder(self, curr):
        if curr is not None:
            self.inorder(curr.left)
            print(curr.emp_id, curr.name)
            self.inorder(curr.right)

    # Preorder
    def preorder(self, curr):
        if curr is not None:
            print(curr.emp_id, curr.name)
            self.preorder(curr.left)
            self.preorder(curr.right)

    # Postorder
    def postorder(self, curr):
        if curr is not None:
            self.postorder(curr.left)
            self.postorder(curr.right)
            print(curr.emp_id, curr.name)

    # Minimum
    def minimum(self):
        curr = self.root

        if curr is None:
            print("No employees")
            return

        while curr.left is not None:
            curr = curr.left

        print("Minimum:", curr.emp_id, curr.name)

    # Maximum
    def maximum(self):
        curr = self.root

        if curr is None:
            print("No employees")
            return

        while curr.right is not None:
            curr = curr.right

        print("Maximum:", curr.emp_id, curr.name)

    # Search
    def search(self, emp_id):
        curr = self.root

        while curr is not None:
            if emp_id == curr.emp_id:
                print("Employee found:", curr.emp_id, curr.name)
                return

            elif emp_id < curr.emp_id:
                curr = curr.left

            else:
                curr = curr.right

        print("Employee not found")

    # Delete
    def delete(self, emp_id):
        self.root = self.delete_node(self.root, emp_id)

    def delete_node(self, curr, emp_id):
        if curr is None:
            return None

        if emp_id < curr.emp_id:
            curr.left = self.delete_node(curr.left, emp_id)

        elif emp_id > curr.emp_id:
            curr.right = self.delete_node(curr.right, emp_id)

        else:
            if curr.left is None:
                return curr.right

            elif curr.right is None:
                return curr.left

            temp = curr.right

            while temp.left is not None:
                temp = temp.left

            curr.emp_id = temp.emp_id
            curr.name = temp.name

            curr.right = self.delete_node(curr.right, temp.emp_id)

        return curr


# Main Program

b = BST()

# Insert employees
b.insert(105, "Yash")
b.insert(102, "Rahul")
b.insert(108, "Amit")
b.insert(101, "Priya")
b.insert(106, "Sneha")

print("\nInorder:")
b.inorder(b.root)

print("\nPreorder:")
b.preorder(b.root)

print("\nPostorder:")
b.postorder(b.root)

print("\nMinimum:")
b.minimum()

print("\nMaximum:")
b.maximum()

print("\nSearch:")
b.search(106)

print("\nDelete:")
b.delete(102)

print("\nAfter deleting:")
b.inorder(b.root)