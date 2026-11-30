#Hash Table Insertion using Division (Modulo) Method

size = int(input("Enter hash table size: "))
table = [-1] * size
n = int(input("Enter number of elements: "))
for i in range(n):
 key = int(input("Enter element: "))
 index = key % size
 start = index
 while table[index] != -1:
 index = (index + 1) % size
 if index == start:
 print("Hash table is full!")
 break
 else:
 table[index] = key
 print("Inserted at index:", index)
print("Hash Table:")
for i in range(size):
 print(i, ":", table[i])
