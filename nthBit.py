# Progra, to check if the nth bit is set or not

def setOrNot(number, n):

    # Make a mask variable by left shiting 1 (k-1) times and check if (n AND mask) equals 1 or 0
    if number & (1 << (n-1)):
        print("\nSet")
    else:
        print("\nNot Set")


number = int(input("Enter a number: "))
n = int(input("Enter the bit number: "))
setOrNot(number, n)