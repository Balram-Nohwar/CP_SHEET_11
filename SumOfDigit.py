def sum_No(n):
    if n == 0:
        return 0
    return (n % 10) + sum_No(n // 10)
N =int(input())
print(sum_No(N))