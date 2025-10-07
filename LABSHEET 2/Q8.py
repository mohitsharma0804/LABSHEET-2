# Program 8: Check substring

main_string = input("Enter main string: ")
sub_string = input("Enter substring to search: ")

if sub_string in main_string:
    print(f"'{sub_string}' found in '{main_string}'")
else:
    print(f"'{sub_string}' NOT found in '{main_string}'")
