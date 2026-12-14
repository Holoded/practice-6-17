import numpy as np

n = 1
m = 1


def function_a():
    '''Вычислить сумму элементов каждого столбца и строки.'''
    str_sum = np.sum(arr, axis=1)
    column_sum = np.sum(arr, axis=0)
    for i in range(n):
        print(f'Сумма элементов {i+1} строки:', str_sum[i])
    for j in range(m):
        print(f'Сумма элементов {j+1} столбца:', column_sum[j])


def function_b():
    '''Найти среднее арифметическое каждого из столбцов.'''
    column_sum = np.sum(arr, axis=0)
    print(column_sum/m)


def function_c():
    '''Упорядочить по возрастанию элементы каждого столбца.'''
    sorted_arr = np.sort(arr, axis=0)
    return sorted_arr


def function_d():
    '''Найти номер строки, для которой среднеарифметическое значение ее
    элементов имеет максимальное значение.
    '''
    str_sum = np.sum(arr, axis=1)
    str_number = np.argmax(str_sum/n) + 1
    print(str_number)


def function_e():
    '''Найти минимальный элемент среди максимальных элементов строк двумерного
    массива целых чисел. Определить номер строки и столбца такого элемента.
    '''
    str_max = np.max(arr, axis=1)
    target_value = np.min(str_max)
    str_index, column_inex = np.where(arr == target_value)
    print('Позиция элемента:', str_index[0], column_inex[0])


def function_f():
    '''Заменить все элементы, которые меньше 10, числом 42.'''
    arr[arr < 10] = 42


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
            arr = np.empty((n, m), dtype=int)
            for i in range(n):
                for j in range(m):
                    print(f'Введите элемент {i} {j}')
                    arr[i][j] = int(input())

        elif choose == '2':
            rng = np.random.default_rng()
            arr = rng.integers(0, 101, size=(n, m))
        elif choose == '3':
            continue
        else:
            print('Введено недопустимое значение')
            break
    if action == '3':
        print(arr)
    if action == '4':
        func = input('Функция:\n'
                     'a)Вычислить сумму элементов каждого столбца и строки\n'
                     'b)Найти среднее арифметическое каждого из столбцов\n'
                     'c)Упорядочить по возрастанию элементы каждого столбца\n'
                     'd)Найти номер строки, для которой среднеарифметическое '
                     'значение ее элементов имеет максимальное значение\n'
                     'e)Найти минимальный элемент среди максимальных '
                     'элементов строк двумерного массива целых чисел. '
                     'Определить номер строки и столбца такого элемента\n'
                     'f)Заменить все элементы, которые меньше 10, числом 42\n')
        if func == 'a':
            function_a()
        if func == 'b':
            function_b()
        if func == 'c':
            arr = function_c()
        if func == 'd':
            function_d()
        if func == 'e':
            function_e()
        if func == 'f':
            function_f()

    if action == '5':
        break
