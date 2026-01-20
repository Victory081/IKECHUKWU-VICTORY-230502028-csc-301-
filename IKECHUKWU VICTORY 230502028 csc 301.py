class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)

def preorder(root):
    if root:
        print(root.data, end=" ")
        preorder(root.left)
        preorder(root.right)

def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.data, end=" ")
        
root = Node(23)
root.left = Node(5)
root.right = Node(18)
root.left.left = Node(70)
root.left.right = Node(10)
root.left.right.left = Node(8)
root.right.left = Node(15)
root.right.left.right = Node(12)

print("Inorder:")
inorder(root)

print("\nPreorder:")
preorder(root)

print("\nPostorder:")
postorder(root)

def height(root):
    if root is None:
        return 0
    return 1 + max(height(root.left), height(root.right))

print("Height of the tree:", height(root))
