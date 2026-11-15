t = (1,2,3,3,2,1)
def pal(t):
    if t ==t[::-1]:
        return True
    else:
        return False
t = (1,2,3,3,2,1)
if (pal(t))==True:
    print("The tuple is a palindrome")
else:
    print("The tuple is not a palindrome")