A=[list(map(int,input().split())) for _ in range(2)]
B=[list(map(int,input().split())) for _ in range(2)]
result=[]
for i in range(2):
    row=[]
    for j in range(2):
        row.append(A[i][j]+B[i][j])
        result.append(row)
    for r in result:
        print(r)

        
              