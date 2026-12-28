x = int(input("Enter a number: "))
print("The digits in the number are:")

while x > 0:
    print(x%10)
    x = x // 10
