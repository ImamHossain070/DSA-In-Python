x = int(input("Enter a number: "))
print("The digits in the number are:")
num = x
while num > 0:
    print(num%10,end=" ")
    num = num // 10
