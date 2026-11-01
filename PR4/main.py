import numpy as np

while True:
    n, m = map(int, input('Введите размер массива:').split())

    choose = input('Действие:\n'
                   '1.Заполнить вручную\n'
                   '2.Заполнить случайными данными\n'
                   '3.Назад\n')
    if choose == '1':
        arr = np.empty((n, m))

        for i in range(n):
            for j in range(m):
                print(f'Введите элемент {i} {j}')
                arr[i][j] = int(input())

    elif choose == '2':
        rng = np.random.default_rng()
        arr = rng.integers(0, 101, size=(n, m))
    elif choose ==  '3':
        continue
    else:
        print('Введено недопустимое значение')
        break
    print(arr)
    break