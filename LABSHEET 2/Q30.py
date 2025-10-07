# Program 30: Strong number check

num = int(input("Enter a number: "))
original = num
sum_fact = 0

while num > 0:
    digit = num % 10

    # calculate factorial of digit
    fact = 1
    for i in range(1, digit + 1):
        fact *= i

    sum_fact += fact
    num //= 10

if sum_fact == original:
    print(original, "is a Strong number.")
else:
    print(original, "is NOT a Strong number.")
