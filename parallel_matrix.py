from multiprocessing import Pool
import time

def multiply_row(args):
    row, B = args
    return [sum(row[k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))]

if __name__ == "__main__":   # <<< WAJIB di Windows

    A = [[1,2,3],[4,5,6],[7,8,9]]
    B = [[9,8,7],[6,5,4],[3,2,1]]

    start = time.time()
    with Pool() as p:
        result = p.map(multiply_row, [(row,B) for row in A])
    end = time.time()

    print("Hasil:", result)
    print("Waktu eksekusi paralel:", end-start)