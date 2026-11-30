# Delete a Node from a Doubly Linked List

class Node:
 def __init__(self, data):
 self.data = data
 self.prev = None
 self.next = None
class DoublyLinkedList:
 def __init__(self):
 self.head = None
 def insert(self, data):
 new_node = Node(data)
 if self.head is None:
 self.head = new_node
 return
 temp = self.head
 while temp.next:
 temp = temp.next
 temp.next = new_node
 new_node.prev = temp
 def delete_beginning(self):
 if self.head is None:
 print("List is empty")
 return
 self.head = self.head.next
 if self.head:
 self.head.prev = None
 print("First node deleted")
 def delete_end(self):
 if self.head is None:
 print("List is empty")
 return
 temp = self.head
 if temp.next is None:
 self.head = None
 else:
 while temp.next:
 temp = temp.next
 temp.prev.next = None
 print("Last node deleted")
def delete_position(self, pos):
 if self.head is None or pos < 1:
 print("Invalid position")
 return
 temp = self.head
 for i in range(pos - 1):
 if temp is None:
 break
 temp = temp.next
 if temp is None:
 print("Invalid position")
 return
 if temp.prev:
 temp.prev.next = temp.next
 else:
 self.head = temp.next
 if temp.next:
 temp.next.prev = temp.prev
 print("Node deleted")
def display(self):
 temp = self.head
 if temp is None:
 print("List is empty")
 return
 while temp:
 print(temp.data, end=" <-> ")
 temp = temp.next
 print("None")
dll = DoublyLinkedList()
n = int(input("Enter number of nodes: "))
for i in range(n):
 data = int(input("Enter data: "))
 dll.insert(data)
while True:
 print("\\n1. Delete Beginning")
 print("2. Delete Position")
 print("3. Delete End")
 print("4. Display")
 print("5. Exit")
 ch = int(input("Enter choice: "))
 if ch == 1:
 dll.delete_beginning()
 elif ch == 2:
 pos = int(input("Enter position: "))
 dll.delete_position(pos)
 elif ch == 3:
 dll.delete_end()
 elif ch == 4:
 dll.display()
 elif ch == 5:
 break
 else:
 print("Invalid choice")
