x = str(input("Enter a character: "))
if x.isalpha():
    print("It's an alphabet.")
elif x.isdigit():
    print("It's a digit not an alphabet. Please try an alphabet.")
else:
    print("It's not an alphabet.")