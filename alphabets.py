#pyramid alphabet pattern 
n=int(input())
for i in range(1, n+1):
    for j in range(i, n+1):
        print(" ",end="")
    for j in range(1,i+1):
        print(chr(64+j),end="")
    for j in range(i,1,-1):
        print(chr(64+j-1),end="")
    print()