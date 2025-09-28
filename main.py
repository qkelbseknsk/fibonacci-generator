def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n-1) + fib_recursive(n-2)

def fib_iterative(n):
    a, b = 0, 1
    sequence = []
    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b
    return sequence

def main():
    try:
        n = int(input("生成项数: "))
        method = input("recursive/iterative: ")
        if method == 'recursive':
            for i in range(n):
                print(fib_recursive(i), end=' ')
        elif method == 'iterative':
            print(fib_iterative(n))
        else:
            print("无效方法")
    except ValueError:
        print("请输入整数")

main()
