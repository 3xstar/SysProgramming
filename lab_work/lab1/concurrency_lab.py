import random
import concurrent.futures
import asyncio
import time


# функция для генерации массивов массивов случайных чисел в заданном диапазоне
def array_setup(random_range: int, array_length: int, array_count: int) -> list:
    result = []

    for _ in range(array_count):
        result.append([random.randint(1, random_range) for _ in range(array_length)])

    return result

array1 = array_setup(1000, 1000, 20)
array2 = array_setup(1000, 10000, 20)
array3 = array_setup(1000, 100000, 20)


# последовательный способ (перебор элементов в пределах массивов в массиве)
def array_sum(array: list) -> int:
    sum = 0

    for sub_array in range(len(array)):
        for element in range(len(array[sub_array])):
            sum += array[sub_array][element]

    return sum


# вспомогательная функция для поточного и асинхронного способа (перебор элементов в пределах массива)
def simply_array_sum(array: list) -> int:
    sum = 0

    for element in range(len(array)):
        sum += array[element]

    return sum


# поточный способ (разделяем массивы по потокам, применяя вспомогательную функцию, а затем суммируем)
def thread_array_sum(array: list) -> int:
    sum = 0 

    with concurrent.futures.ThreadPoolExecutor() as executor:
        sum_values = executor.map(simply_array_sum, array)

    for value in sum_values:
        sum += value

    return sum


# асинхронный способ (разделяем массивы по задачам, применяя вспомогательную функцию, а затем суммируем)
async def async_array_sum(array: list) -> int:
    sum = 0
    tasks = []

    for sub_array in array:
        task = asyncio.create_task(asyncio.to_thread(simply_array_sum, sub_array))
        tasks.append(task)

    for task in tasks:
        sum += await task

    return sum



print("===ПОСЛЕДОВАТЕЛЬНЫЙ СПОСОБ===")    
start_time = time.perf_counter()
array1_m1 = array_sum(array1)
array2_m1 = array_sum(array2)
array3_m1 = array_sum(array3)
method1_time = time.perf_counter() - start_time

print("Array1 сумма (1000 элементов): ", array1_m1)
print("Array2 сумма (10000 элементов): ", array2_m1)
print("Array3 сумма (100000 элементов): ", array3_m1)
print(f"Время выполнения: {method1_time:.3f} сек.")


print('\n')


print("===ПОТОЧНЫЙ СПОСОБ===")
start_time = time.perf_counter()
array1_m2 = thread_array_sum(array1)
array2_m2 = thread_array_sum(array2)
array3_m2 = thread_array_sum(array3)
method2_time = time.perf_counter() - start_time

print("Array1 сумма (1000 элементов): ", array1_m2)
print("Array2 сумма (10000 элементов): ", array2_m2)
print("Array3 сумма (100000 элементов): ", array3_m2)
print(f"Время выполнения: {method2_time:.3f} сек.")


print('\n')


print("===АСИНХРОННЫЙ СПОСОБ===")
start_time = time.perf_counter()
array1_m3 = asyncio.run(async_array_sum(array1))
array2_m3 = asyncio.run(async_array_sum(array2))
array3_m3 = asyncio.run(async_array_sum(array3))
method3_time = time.perf_counter() - start_time

print("Array1 сумма (1000 элементов): ", array1_m3)
print("Array2 сумма (10000 элементов): ", array2_m3)
print("Array3 сумма (100000 элементов): ", array3_m3)
print(f"Время выполнения: {method3_time:.3f} сек.")


print('\n')


print("===СРАВНЕНИТЕЛЬНАЯ ТАБЛИЦА===")
print("========================================")
print(f"Последовательный способ: {method1_time:.3f} сек.")
print(f"Поточный способ: {method2_time:.3f} сек.")
print(f"Асинхронный способ: {method3_time:.3f} сек.")
print("========================================")


print('\n')


print("===ПРОВЕРКА СОВПАДЕНИЯ СУММ===")
result = ""
if (array1_m1 == array1_m2 == array1_m3 and 
    array2_m1 == array2_m2 == array2_m3 and 
    array3_m1 == array3_m2 == array3_m3):
    print("Суммы совпадают")
    result = "Суммы совпадают"
else:
    print("Суммы не совпадают")
    result = "Суммы не совпадают"



# запись результатов в файл results.txt
with open("results.txt", 'w', encoding="utf-8") as f:
    f.write(f"Последовательный способ: {method1_time:.3f} сек.")
    f.write(f"\nПоточный способ: {method2_time:.3f} сек.")
    f.write(f"\nАсинхронный способ: {method3_time:.3f} сек.")
    f.write(f"\nРезультат проверки: {result}")