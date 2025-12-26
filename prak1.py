myList = []

def pushBack(arr, value):
    arr.append(value)
    return arr

def pushFront(arr, value):
    arr.insert(0, value)
    return arr

def insert(arr, index, value):
    try:
        arr.insert(index, value)
        return arr
    except IndexError:
        print("Ошибка: Индекс находится за пределами диапазона.")
        return arr

def remove(arr, index):
    try:
        arr.pop(index)
        return arr
    except IndexError:
        print("Ошибка: Индекс находится за пределами диапазона.")
        return arr

def find(arr, value):
    try:
        index = arr.index(value)
        return index
    except ValueError:
        print(f"Элемент {value} не найден.")
        return -1

# пример использования:
print(pushBack(myList,4))
print(pushFront(myList,5))
