#Write a recursive function to find the sum of the first N natural numbers.
a=int(input())
def Sum1(n):
    if (n==1):
        return 1
    else:
        return n + Sum1(n-1)
print(Sum1(a))