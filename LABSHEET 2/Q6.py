# Program 6: Check if triangle is valid

a = float(input("Enter first angle: "))
b = float(input("Enter second angle: "))
c = float(input("Enter third angle: "))

if a > 0 and b > 0 and c > 0 and (a + b + c == 180):
    print("The triangle is valid.")
else:
    print("The triangle is NOT valid.")
