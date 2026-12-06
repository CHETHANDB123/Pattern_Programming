n=9
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if (i<=(n+1)//2 and i==j) or (i<=(n+1)//2 and i+j==n+1):
            print("*",end=' ')
        else:
            print(" ",end=' ')
    print("")


print("-------------------------------")


n=9
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if (i>=(n+1)//2 and i==j) or (i>=(n+1)//2 and i+j==n+1):
            print("*",end=' ')
        else:
            print(" ",end=' ')
    print("")


print("+++++++++++++++++++++++++++++++++++")


n=9
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if (j<=(n+1)//2 and i==j) or (j<=(n+1)//2 and i+j==n+1):
            print("*",end=' ')
        else:
            print(" ",end=' ')
    print("")



print("+++++++++++++++++++++++++++++++++++")


n=9
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if (j>=(n+1)//2 and i==j) or (j>=(n+1)//2 and i+j==n+1):
            print("*",end=' ')
        else:
            print(" ",end=' ')
    print("")