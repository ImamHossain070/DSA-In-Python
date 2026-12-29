from math import sqrt
n = int(input("Enter a number: "))

num = n
result = set()
for i in range(1, int(sqrt(num)) + 1):
    if num % i == 0:
        result.add(i)
        result.add(num // i)

print(f"The factors of {num} are {result}")