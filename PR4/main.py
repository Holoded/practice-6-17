import numpy as np
n = 1
m = 1
arr = np.empty((n, m))
while True:
    action = input('Действие:\n'
                   '1.Ввести размер массива\n'
                   '2.Создание массива\n'
                   '3.Просмотр массива\n'
                   '4.Выполнение функций\n'
                   '5.Выход\n')
    if action == '1':
        n, m = map(int, input('Введите размер массива:').split())
    if action == '2':
        choose = input('Действие:\n'
                       '1.Заполнить вручную\n'
                       '2.Заполнить случайными данными\n'
                       '3.Назад\n')
        if choose == '1':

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
    if action == '3':
        print(arr)
    if action == '4':
        continue
    if action == '5':
        break