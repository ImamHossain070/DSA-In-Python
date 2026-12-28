"""A palindrome is a number or string which means the same if you read forwared and backward.
Q: Check if a given number is palindrome or not. do not convert the number into a string"""

n = int(input("Enter a number: "))
num = n
result = 0

while num > 0:
    ld = num % 10
    result = result * 10 + ld
    num //= 10

print(f"{"The number is a palindrome" if n == result else "The number is not a palindrome"}")

# tc is O(log10(num)), sc O(1)