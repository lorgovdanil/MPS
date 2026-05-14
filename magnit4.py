import numpy as np
import random
import matplotlib.pyplot as plt


def next(T):
    if (T > (16 * 60)) and (T < (20 * 60)):  # 16:00-20:00
        a = 2.5
    else:
        a = 1.5
    r = random.random()
    return -1 / a * np.log(1 - r)


def process():
    return random.randint(1, 50) * 0.1


def work(sales, hours):
    allcust = 0
    sales_time = np.zeros(sales)
    save_cust = np.zeros(sales)
    exit = 0
    T = 0
    while T < hours:
        t = next(T)
        T = T + t

        allcust += 1
        check = True
        for i in range(0, sales):
            if sales_time[i] <= T:
                sales_time[i] = T + process()
                save_cust[i] += 1
                check = False
                break
        if check:
            exit += 1
    return save_cust, exit, allcust


sales = 10
days = 1000
hours = 12 * 60  # 10:00-22:00
repeat = 10

save_customers = np.zeros((repeat, sales))
exit_customers = np.zeros(repeat)

summ_exit_customers = 0
customers = 0
all_customers = np.zeros(repeat)
for i in range(repeat):
    for j in range(days):
        save_cust, exit, allcust = work(sales, hours)

        all_customers[i] += allcust
        exit_customers[i] += exit
        save_customers[i] += save_cust

    exit_customers[i] = exit_customers[i] / days
    save_customers[i] = save_customers[i] / days
    all_customers[i] = all_customers[i] / days

    summ_exit_customers += exit_customers[i]
    customers += all_customers[i]

summ_exit_customers = summ_exit_customers / repeat
customers = customers / repeat
print(customers)

_, ax = plt.subplots(figsize=(14, 7))
x = np.arange(repeat)
width = 0.07

for col in range(sales):
    offset = (col - sales / 2) * width
    ax.bar(x + offset, save_customers[:, col], width,
           label=f'касса {col + 1}',
           alpha=0.8)

ax.set_xlabel(f'Среднее количество пропущенных покупателей = {summ_exit_customers}'
              f' Среднее количество всего покупателей = {customers}')
ax.set_xticks(x)
ax.set_xticklabels([f'{i + 1} повторение' for i in range(repeat)])
ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=9)
ax.grid(axis='y', alpha=0.3, linestyle='--')

plt.tight_layout()
plt.show()
