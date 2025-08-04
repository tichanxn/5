def sequence1():
    # 1) 1, 3, 5, …, 21
    i = 1
    while i <= 21:
        print(i, end=' ')
        i += 2
    print()

def sequence2():
    # 2) 2, 5, 8, 11, 13, 14, 17 (ตามโจทย์กำหนดไม่ใช่ลำดับคณิตศาสตร์ทั่วไป)
    arr = [2, 5, 8, 11, 13, 14, 17]
    idx = 0
    while idx < len(arr):
        print(arr[idx], end=' ')
        idx += 1
    print()

def sequence3():
    # 3) 100, 90, 80, …, -100
    n = 100
    while n >= -100:
        print(n, end=' ')
        n -= 10
    print()

def sequence4():
    # 4) -30, -20, -10, 0, 10, 20, 30
    n = -30
    while n <= 30:
        print(n, end=' ')
        n += 10
    print()

def sequence5():
    # 5) 15, 23, 31, 39, 47, 55
    n = 15
    while n <= 55:
        print(n, end=' ')
        n += 8
    print()

if __name__ == "__main__":
    print("Sequence 1:", end=' ')
    sequence1()
    print("Sequence 2:", end=' ')
    sequence2()
    print("Sequence 3:", end=' ')
    sequence3()
    print("Sequence 4:", end=' ')
    sequence4()
    print("Sequence 5:", end=' ')
    sequence5()
