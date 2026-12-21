n=5
for j in range(n):
    for i in range(j+1):
        print("*",end="")

    print()
for i in range(n):
    for j in range(n-i-1):
        print("*",end="")
    print()