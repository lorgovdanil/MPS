import math
import random
import numpy as np
import matplotlib.pyplot as plt


# Nk(0, 1)
def rand():
    nk01 = 0
    for i in range(12):
        r = random.random()
        nk01 += r
    nk01 = nk01 - 6
    return nk01


# Выстрел (нахождение угла, скорости и расстояния)
def nk(malp, mv, sigm_alp, sigm_v, N):
    result = np.zeros((3, N))
    for i in range(N):
        alpi = malp + sigm_alp * rand()
        vi = mv + sigm_v * rand()
        si = length(vi, alpi)
        result[0][i] = alpi
        result[1][i] = vi
        result[2][i] = si
    return result


# Исследование (Мат ожидание и дисперсия)
def research(result, N):
    summM = 0
    summD = 0
    for i in range(N):
        z = result[2][i]
        summM += z
        summD += z ** 2
    M = summM / N
    D = pow(summD / N - M ** 2, (1 / 2))
    return M, D


# Нахождение расстояния
def length(v, alp):
    s = v ** 2 * math.sin(2 * alp) / 9.8
    return s


alpha = 37  # угол
alp = math.radians(alpha)
s = 1000  # дистанция
g = 9.8  # ускорение свободного падения
mv = pow(s * g / math.sin(2 * alp), (1 / 2))  # начальная скорость
print(f"Начальная скорость при {alpha} град = {mv}")

n_total = 20000  # общее количество повторов
n_points = n_total // 10  # количество точек для графиков мат ожидания и дисперсии

sigm_alp = math.radians(1)  # сигма на альфа
sigm_v = 1  # сигма на скорость
delta = 50  # дельта на область попадания

all_shots = nk(alp, mv, sigm_alp, sigm_v, n_total)

miss = 0
for i in range(n_total):
    si = all_shots[2][i]
    if (si < 1000 - delta / 2) or (si > 1000 + delta / 2):
        miss += 1

print()
print(f"Число попаданий {n_total - miss}")
print(f"Число выстрелов = {n_total}")
print(f"Вероятность попадания = {(n_total - miss) / n_total}, при 1000+-{delta / 2}")

result = np.zeros((3, n_points))

l = 0
for N in range(10, n_total + 1, 10):
    res = nk(alp, mv, sigm_alp, sigm_v, N)
    M, D = research(res, N)
    result[0][l] = N
    result[1][l] = M
    result[2][l] = D
    l += 1

plt.figure(figsize=(15, 5))

plt.subplot(1, 3, 1)
plt.plot(result[0], result[1], color='red')
plt.xlabel('Количество испытаний')
plt.title('Мат ожидание')

plt.subplot(1, 3, 2)
plt.plot(result[0], result[2], color='blue')
plt.xlabel('Количество испытаний')
plt.title('Среднеквадратичное отклонение')

plt.subplot(1, 3, 3)
n_bins = 69
counts, bins, patches = plt.hist(all_shots[2], bins=n_bins, color='green', alpha=0.7,
                                 edgecolor='black', density=False)
plt.xlabel('Дальность выстрелов')
plt.title('Количество попаданий')

plt.show()
