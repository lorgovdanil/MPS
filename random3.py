import random


def next(k, r, b, m):
    return (k * r + b) % m


def dupl(r):
    check = set()
    count = 0
    for num in r:
        if num in check:
            print("---ЧИСЛА ПОВТОРЯЮТСЯ---")
            print(f"Количество чисел до первого повторения = {count}")
            break
        check.add(num)
        count += 1


def control(r, M, l):
    rr = 0
    rl = 0
    D = 0
    for i in r:
        D += (i - M) ** 2
        if i > 0.5:
            rr += 1
        else:
            rl += 1
    D = D / l

    return D, rl, rr


def generator(k, r, b, m, l):
    summ = 0

    for i in range(l):
        r.append(next(k, r[i], b, m))
        r[i] = r[i] / (m - 1)
        summ += r[i]
    r[l] = r[l] / (m - 1)
    summ += r[l]

    M = summ / l
    dupl(r)

    print(f"Мат ожидание = {M}")

    D, rl, rr = control(r, M, l)

    print(f"Дисперсия = {D}")
    print(f"Частотный тест = {(M + D ** (1 / 2)) - (M - D ** (1 / 2))}")
    print(f"Меньше 0,5 = {rl / l}, больше 0,5 = {rr / l}")


def rand(l):
    r = []
    summ = 0
    for i in range(l + 1):
        r.append(random.uniform(0, 1))
        summ += r[i]

    M = summ / l
    dupl(r)

    print(f"Мат ожидание = {M}")

    D, rl, rr = control(r, M, l)

    print(f"Дисперсия = {D}")
    print(f"Частотный тест = {(M + D ** (1 / 2)) - (M - D ** (1 / 2))}")
    print(f"Меньше 0,5 = {rl / l}, больше 0,5 = {rr / l}")


r = [12345]
k = 123456789
b = 12345
m = 2 ** 31
l = 10 ** 6

print("Генератор случайных чисел")
generator(k, r, b, m, l)
print()
print("Встроенный генератор случайных чисел")
rand(l)
