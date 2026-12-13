
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # Insert node
    def insert(self, root, data):
        if root is None:
            return Node(data)

        if data < root.data:
            root.left = self.insert(root.left, data)
        else:
            root.right = self.insert(root.right, data)

        return root

    # Search node
    def search(self, root, key):
        if root is None:
            return False

        if root.data == key:
            return True
        elif key < root.data:
            return self.search(root.left, key)
        else:
            return self.search(root.right, key)

    # Inorder (Left, Root, Right)
    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)

    # Preorder (Root, Left, Right)
    def preorder(self, root):
        if root:
            print(root.data, end=" ")
            self.preorder(root.left)
            self.preorder(root.right)

    # Postorder (Left, Right, Root)
    def postorder(self, root):
        if root:
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.data, end=" ")

    # Minimum value
    def minimum(self, root):
        while root.left:
            root = root.left
        return root.data

    # Maximum value
    def maximum(self, root):
        while root.right:
            root = root.right
        return root.data


# Main program
tree = BST()

values = [50, 30, 70, 20, 40, 60, 80]

for value in values:
    tree.root = tree.insert(tree.root, value)

print("Inorder:")
tree.inorder(tree.root)

print("\nPreorder:")
tree.preorder(tree.root)

print("\nPostorder:")
tree.postorder(tree.root)

print("\nMinimum:", tree.minimum(tree.root))
print("Maximum:", tree.maximum(tree.root))

key = 40
if tree.search(tree.root, key):
    print("Element Found")
else:
    print("Element Not Found")
