A=[list(map(int,input().split())) for _ in range(2)]
# B=[list(map(int,input().split())) for _ in range(2)]
result=[]
for i in range(2):
    row=[]
    for j in range(2):
        row.append(A[j][i])
    result.append(row)
print(*result,end=" ")
        
              