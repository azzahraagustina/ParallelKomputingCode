from multiprocessing import Process

def task1():
    print("Task 1: hitung kuadrat")
    for i in range(5):
        print(i*i)

def task2():
    print("Task 2: hitung kubik")
    for i in range(5):
        print(i*i*i)

if __name__ == "__main__":   # <<< WAJIB

    p1 = Process(target=task1)
    p2 = Process(target=task2)

    p1.start()
    p2.start()

    p1.join()
    p2.join()