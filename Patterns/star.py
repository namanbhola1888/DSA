# n = int(input(""))


# Square

n = 5

for row in range(n):
    print("*" * n)


# left triangle

for row in range(n+1):
    print("*" * row)


# right triangle

for row in range(n+1):
    print(" " * n + "*" * row)
    n -= 1


# Pyramid

n = 5
for row in range(1, 2*n, 2):
    print(" " * (n - row//2 - 1) + "*" * row)