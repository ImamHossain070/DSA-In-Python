"""Q: Check a number is armstrong or not? """

n = int(input("Enter a number: "))
num = n
numberOfDigits = len(str(num))
total = 0

while num > 0:
    lastDigit = num % 10
    total += lastDigit ** numberOfDigits
    num //= 10

print(f"{"Armstron Number" if n == total else "Not an Armstrong Number"}")