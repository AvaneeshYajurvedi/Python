#Search an Element in a Singly Linked List

class Node:
 def __init__(self, data):
 self.data = data
 self.next = None
class LinkedList:
 def __init__(self):
 self.head = None
 def insert(self, data):
 new_node = Node(data)
 if self.head is None:
 self.head = new_node
 else:
 temp = self.head
 while temp.next:
 temp = temp.next
 temp.next = new_node
 def search(self, key):
 temp = self.head
 position = 1
 while temp:
 if temp.data == key:
 print("Element found at position:", position)
 return
 temp = temp.next
 position += 1
 print("Element not found")
ll = LinkedList()
n = int(input("Enter number of nodes: "))
for i in range(n):
 data = int(input("Enter data: "))
 ll.insert(data)
key = int(input("Enter element to search: "))
ll.search(key)
