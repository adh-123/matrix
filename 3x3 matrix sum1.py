n,m=map(int,input().split())
a=[list(map(int,input().split())) for _ in range(n)]
for i in range(n):
    for j in range(m):
        print(sum(a[x][y] for x in range(i-1,i+2) for y in range(j-1,j+2)
                  if 0<=x<n and 0<=y<m and (x,y)!=(i,j)),end=" ")
    print()