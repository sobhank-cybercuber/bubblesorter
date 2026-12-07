import random

array = []
index = 0

for _ in range(random.randint(15, 50)):
    array.append(random.randint(1, 100))

while index < len(array) - 1:
    if array[index] > array[index + 1]:
        temp = array[index]
        array[index] = array[index + 1]
        array[index + 1] = temp
        index = 0
    else:
        index += 1

print("Sorted array:", array)