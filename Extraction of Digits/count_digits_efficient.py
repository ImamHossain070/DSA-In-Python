"""Q: count number of digit in a given number"""
from math import *
x = int(input("Enter a number: "))
print(f"Number of digits in {x} are {int(log10(x)+1)}")

# TC will be O(1) and SC will be O(1)