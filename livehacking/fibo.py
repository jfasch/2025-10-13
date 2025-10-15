def fibo():
    a, b = 1, 1
    yield a
    yield b

    while True:
        c = a + b
        yield c
        a, b = b, c

if __name__ == '__main__':
    for num in fibo():
        print(num)
