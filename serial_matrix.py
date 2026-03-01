# Perkalian matrix secara serial (satu core / satu proses)

import time

def multiply_matrix(A, B):
    result = [[0]*len(B[0]) for _ in range(len(A))]
    for i in range(len(A)):
        for j in range(len(B[0])):
            for k in range(len(B)):
                result[i][j] += A[i][k] * B[k][j]
    return result

A = [[1,2,3],[4,5,6],[7,8,9]]
B = [[9,8,7],[6,5,4],[3,2,1]]

start = time.time()
C = multiply_matrix(A,B)
end = time.time()

print("Hasil:", C)
print("Waktu eksekusi serial:", end-start)