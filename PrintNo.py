def print_number(x):
    if x==0:
        return 
    print_number(x-1)
    print(x,end=" ")
a=int(input())
print_number(a)