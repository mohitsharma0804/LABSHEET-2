# Program 1: Check if a number is a multiple of both 3 and 7

num = int(input("Enter a number: "))

if num % 3 == 0 and num % 7 == 0:
    print(f"{num} is a multiple of both 3 and 7.")
else:
    print(f"{num} is not a multiple of both 3 and 7.")
