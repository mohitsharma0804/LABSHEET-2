# Program 27: Multiplication table from 1 to 10

for i in range(1, 11):
    print(f"\nMultiplication Table of {i}")
    for j in range(1, 11):
        print(f"{i} x {j} = {i * j}")
