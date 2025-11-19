#Write a recursive function to find the factorial of a number.
a=int(input())
def fact(n):
    if (n==0 or n==1):
        return 1
    else:
        return n * fact(n-1)
print(fact(a))