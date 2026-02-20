A=[list(map(int,input().split())) for _ in range(3)]
B=[list(map(int,input().split())) for _ in range(3)]
result=[]
for i in range(3):
    row=[]
    for j in range(3):
        row.append(A[i][j]+B[i][j])
    result.append(row)
for r in result:
    print(*r)

        
              