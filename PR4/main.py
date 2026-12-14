import numpy as np

lines = 1
columns = 1


def function_a():
    '''Вычислить сумму элементов каждого столбца и строки.'''
    str_sum = np.sum(arr, axis=1)
    column_sum = np.sum(arr, axis=0)
    for index, str_sum_element in enumerate(str_sum):
        print(f'Сумма элементов строки {index + 1}:', str_sum_element)
    for index, column_sum_element in enumerate(column_sum):
        print(f'Сумма элементов столбца {index + 1}:', column_sum_element)


def function_b():
    '''Найти среднее арифметическое каждого из столбцов.'''
    column_sum = np.sum(arr, axis=0)
    print(column_sum / lines)


def function_c():
    '''Упорядочить по возрастанию элементы каждого столбца.'''
    sorted_arr = np.sort(arr, axis=0)
    return sorted_arr


def function_d():
    '''Найти номер строки, для которой среднеарифметическое значение ее
    элементов имеет максимальное значение.
    '''
    str_sum = np.sum(arr, axis=1)
    str_number = np.argmax(str_sum / lines) + 1
    print(str_number)


def function_e():
    '''Найти минимальный элемент среди максимальных элементов строк двумерного
    массива целых чисел. Определить номер строки и столбца такого элемента.
    '''
    str_max = np.max(arr, axis=1)
    target_value = np.min(str_max)
    str_index, column_index = np.where(arr == target_value)
    print(f'Элемент: строка {str_index[0] + 1}, столбец {column_index[0] + 1}')


def function_f():
    '''Заменить все элементы, которые меньше 10, числом 42.'''
    arr[arr < 10] = 42


arr = np.empty((lines, columns))
while True:
    print('Действие:')
    print('1. Ввести размер массива')
    print('2. Создание массива')
    print('3. Просмотр массива')
    print('4. Выполнение функций')
    print('5. Выход')
    action = input()
    if action == '1':
        lines, columns = map(int, input('Введите размер массива: ').split())
    if action == '2':
        print('Действие:')
        print('1. Заполнить вручную')
        print('2. Заполнить случайными данными')
        print('3. Назад')
        choose = input()
        if choose == '1':
            arr = np.empty((lines, columns), dtype=int)
            for i in range(lines):
                for j in range(columns):
                    print(f'Введите элемент строки {i + 1} и столбца {j + 1}.')
                    arr[i][j] = int(input())
        elif choose == '2':
            rng = np.random.default_rng()
            arr = rng.integers(0, 101, size=(lines, columns))
        elif choose == '3':
            continue
        else:
            print('Введено недопустимое значение')
            break
    if action == '3':
        print(arr)
    if action == '4':
        print('Функция:')
        print('a) Вычислить сумму элементов каждого столбца и строки')
        print('b) Найти среднее арифметическое каждого из столбцов')
        print('c) Упорядочить по возрастанию элементы каждого столбца')
        print('d) Найти номер строки, для которой среднеарифметическое '
              'значение ее элементов имеет максимальное значение')
        print('e) Найти минимальный элемент среди максимальных элементов '
              'строк двумерного массива целых чисел. Определить номер строки '
              'и столбца такого элемента')
        print('f) Заменить все элементы, которые меньше 10, числом 42')
        func = input()
        if func == 'a':
            function_a()
        elif func == 'b':
            function_b()
        elif func == 'c':
            arr = function_c()
        elif func == 'd':
            function_d()
        elif func == 'e':
            function_e()
        elif func == 'f':
            function_f()
    if action == '5':
        break
