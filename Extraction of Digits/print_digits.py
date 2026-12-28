"""Q: Print all the digits separately number of digit in a given number"""
x = int(input("Enter a number: "))
print("The digits in the number are:")
num = x
while num > 0:
    print(num%10,end=" ")
    num = num // 10

# TC will be O(log10(num)) and SC will be O(1)