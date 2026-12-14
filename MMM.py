n=9
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if j==1 or j==n or (i<=(n+1)//2 and i==j) or (i<=(n+1)//2 and i+j==n+1):
            print("*",end=' ')
        else:
            print(" ",end=' ')
    print("")


print("++++++++++++++++++++++++++++++++++++")


n=9
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if i==(n+1)//2 or j==(n+1)//2 or i+j==n+1 or i==j:
            print(" * ",end='')
        else:
            print("   ",end='')
    print(" ")



print("+++++++++++++++++++++++++++++++++=+++++++++")


n=9
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if i+j==n+1-4 or i==j-4 or i==j+4 or i+j==n+1+4:
            print("*",end=' ')
        else:
            print(" ",end=' ')
    print("")