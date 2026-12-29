"""Given two list n, m find how many times the elements of m comes in the n. n can have elements range 1 to 10, while m can have 10^8 elements"""

n = [1, 1, 5, 3, 5, 2, 10, 8, 3, 2]

m = [1, 3, 10, 12, 15, 7, 2, 9, 100, 30]

hashMap = [0] * (len(n) + 1)

for num in n:
    hashMap[num] += 1

for num in m:
    if num < 1 or num > 10:
        print(f"{num} comes {0} times in n")
    else:
        print(f"{num} comes {hashMap[num]} times in n")


# Python friendly style.
hash_dict = dict()

for num in n:
    hash_dict[num] = hash_dict.get(num, 0) + 1

for num in m:
    print(f"{num} comes in n {hash_dict.get(num, 0)} times")