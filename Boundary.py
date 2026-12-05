n=9
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if i==1 or i==n or j==1 or j==n:
            print("*",end=' ')
        else:
            print(" ",end=' ')
    print("")


print("---------------------------")

n=9
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if i==j or i+j==n+1:
            print("*",end=' ')
        else:
            print(" ",end=' ')
    print("")


print("---------------------------")

n=9
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if (i <= (n + 1 )//2 and (i==j  or i+j == n+1)) or (i>(n + 1)//2 and j==(n+1)//2):   # we cannot use in i or j bcz i+j==n+1 (i!=j)
            print("*",end=' ')
        else:
            print(" ",end=' ')
    print("")


print("+++++++++++++++++++++++++++++++++++")

n=9
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if i+j==n+1 or (j<=(n+1)//2 and i==j):   # Here if i==j u can use i also or j also
            print("*",end=' ')
        else:
            print(" ",end=' ')
    print("")


print("ZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZ")


n=9
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if i+j==n+1 or i==1 or i==n:
            print(" * ",end='')
        else:
            print("   ",end='')
    print(" ")


print("ZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZ")


n=9
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if i==j or j==1 or j==n:
            print(" * ",end='')
        else:
            print("   ",end='')
    print(" ")