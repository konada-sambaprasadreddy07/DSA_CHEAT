n = 6

# Upper isosceles triangle
for i in range(n):
    for j in range(n-i-1):
        print(" ", end="")

    for j in range(2*i+1):
        print("*", end="")

    print()

# Inverted isosceles triangle
for i in range(n):
    for j in range(i):
        print(" ", end="")

    for j in range(2*(n-i)-1):
        print("*", end="")

    print()