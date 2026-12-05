print("Regular Diagonal")
n=5
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if i==1 or i==n or j==1 or j==n or i==j:
            print("*",end=' ')
        else:
            print(" ",end=' ')
    print("")



print("Cross Diagonal")


for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if i==1 or i==n or j==1 or j==n or i+j==n+1:
            print("*",end=' ')
        else:
            print(" ",end=' ')
    print("")


print("--------------------------------")


n=9
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if i+j==n+1 or i==j:
            print(" * ",end='')
        else:
            print("   ",end='')
    print(" ")


print("------------------------------")


n=9
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if i+j==n+1 or i==j or j==1 or j==n:
            print(" * ",end='')
        else:
            print("   ",end='')
    print(" ")


print("---------------------------------------")


n=9
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if j==1 or j==n or i==1 or i==n or i==j or i+j==n+1 or i==(n+1)/2 or j==(n+1)/2:
            print(" * ",end='')
        else:
            print("   ",end='')
    print(" ")


print("++++++++++++++++++++++++++++++++++++++++++")

n=9
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if i==(n+1)/2 or j==(n+1)/2:
            print("*",end=' ')
        else:
            print(" ",end=' ')
    print("")