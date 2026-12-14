n=9
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if i==1 or i==n or j==1 :
            print("*",end=' ')  #CCCCCCCCC
        else:
            print(" ",end=' ')
    print("  ",end=' ')

    for j in range(1,n+1,1):
        if j==1 or j==n or i==(n+1)//2 :
            print("*",end=' ')  #HHHHHHHHHHHHH
        else:
            print(" ",end=' ')
    print("  ",end=' ')

    for j in range(1,n+1,1):
        if j==1 or i==1 or i==n or i==(n+1)//2:
            print("*",end=' ')    #EEEEEEEEE
        else:
            print(" ",end=' ')
    print("  ",end=' ')

    for j in range(1,n+1,1):
            if i==1 or j==(n+1)//2:
                print("*",end=' ')   #TTTTTTTTTT
            else:
                print(" ",end=' ')
    print("  ",end=' ')

    for j in range(1,n+1,1):
            if j==1 or j==n or i==(n+1)//2:
                print("*",end=' ')  #HHHHHHHHHHHH
            else:
                print(" ",end=' ')
    print("  ",end=' ')

    for j in range(1,n+1,1):
            if i+j==n+1-4 or i==j-4 or i==(n+1)//2 or (i>=(n+1)//2 and j==1) or (i>=(n+1)//2 and j==n):
                print("*",end=' ')   #AAAAAAAAAAAAAA
            else:
                print(" ",end=' ')
    print("  ",end=' ')

    for j in range(1,n+1,1):
            if j==1 or j==n or i==j:
                print("*",end=' ')  #NNNNNNNNNNNNNNNN
            else:
                print(" ",end=' ')
    print("  ",end=' ')
    print("")



