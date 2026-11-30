#Binary Search Tree: Insert, Delete, Search and Find Longest Path

class Node:
 def __init__(self, data):
 self.data = data
 self.left = None
 self.right = None
def insert(root, data):
 if root is None:
 return Node(data)
 if data < root.data:
 root.left = insert(root.left, data)
 elif data > root.data:
 root.right = insert(root.right, data)
 return root
def search(root, key):
 if root is None:
 return False
 if root.data == key:
 return True
 if key < root.data:
 return search(root.left, key)
 return search(root.right, key)
def find_min(root):
 while root.left:
 root = root.left
 return root
def delete(root, key):
 if root is None:
 return None
 if key < root.data:
 root.left = delete(root.left, key)
 elif key > root.data:
 root.right = delete(root.right, key)
 else:
 if root.left is None:
 return root.right
 elif root.right is None:
 return root.left
 temp = find_min(root.right)
 root.data = temp.data
 root.right = delete(root.right, temp.data)
 return root
def inorder(root):
 if root:
 inorder(root.left)
 print(root.data, end=" ")
 inorder(root.right)
ef longest_path(root):
 if root is None:
 return []
 left = longest_path(root.left)
 right = longest_path(root.right)
 if len(left) > len(right):
 return [root.data] + left
 else:
   return [root.data] + right
root = None
n = int(input("Enter number of nodes: "))
for i in range(n):
 data = int(input("Enter value: "))
 root = insert(root, data)
while True:
 print("\\n1. Insert")
 print("2. Delete")
 print("3. Search")
 print("4. Find Longest Path")
 print("5. Display Inorder")
 print("6. Exit")
 ch = int(input("Enter choice: "))
 if ch == 1:
 data = int(input("Enter value: "))
 root = insert(root, data)
 elif ch == 2:
 key = int(input("Enter value to delete: "))
 root = delete(root, key)
 elif ch == 3:
 key = int(input("Enter value to search: "))
 if search(root, key):
 print("Element found")
 else:
 print("Element not found")
 elif ch == 4:
 path = longest_path(root)
 print("Longest Path:", path)
 print("Length:", len(path))
 elif ch == 5:
 print("Inorder Traversal:")
 inorder(root)
 print()
 elif ch == 6:
 break
 else:
 print("Invalid choice")
