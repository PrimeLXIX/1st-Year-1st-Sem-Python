matrixA  = [[1,2,3],
            [4,5,6],
            [7,8,9]]
matrixB = [[10, 11, 12],
           [13, 14, 15],
           [16, 17, 18]]

matrixC = [[0]*3 for _ in range(3)]

for r in range(3):
    for c in range(3):
        matrixC[r][c] = matrixA[r][c] + matrixB[r][c]

for r in range(3):
    for c in range(3):
        print(f"{matrixC[r][c]}",end=" ")
    print()