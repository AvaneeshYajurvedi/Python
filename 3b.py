# Priority Queue using Array

pq = []
def insert():
 value = int(input("Enter element: "))
 priority = int(input("Enter priority: "))
 pq.append((value, priority))
 pq.sort(key=lambda x: x[1], reverse=True)
 print("Element inserted successfully")
def delete():
 if len(pq) == 0:
 print("Priority Queue is empty")
 else:
 item = pq.pop()
 print("Deleted element:", item[0])
def display():
 if len(pq) == 0:
 print("Priority Queue is empty")
 else:
 print("Priority Queue:")
 for item in pq:
 print("Element:", item[0],
 "Priority:", item[1])
while True:
 print("\\n1. Insert")
 print("2. Delete Lowest Priority")
 print("3. Display")
 print("4. Exit")
 ch = int(input("Enter choice: "))

if ch == 1:
 insert()
 elif ch == 2:
 delete()
 elif ch == 3:
 display()
 elif ch == 4:
 break
 else:
 print("Invalid choice")
