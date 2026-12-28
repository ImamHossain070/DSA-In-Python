x = int(input("Enter a number: "))
num = x
count = 0
while num > 0:
    num = num // 10
    count += 1

print(f"Number of digits in {x} are {count}")

# TC will be O(log10(num)) and SC will be O(1)
