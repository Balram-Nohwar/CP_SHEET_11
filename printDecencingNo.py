def print_number(x):
    if x==0:
        return 
    print(x,end=" ")
    print_number(x-1)
a=int(input())
print_number(a)