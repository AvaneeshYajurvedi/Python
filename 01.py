import time
n = int(input("Enter a number: "))
start = time.time()
rev = 0
while n > 0:
 digit = n % 10
 rev = rev * 10 + digit
 n = n // 10
end = time.time()
print("Reversed number:", rev)
print("Execution time:", end - start)
