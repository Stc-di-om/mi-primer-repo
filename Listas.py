def double(arr):
    return [x * 2 for x in arr]

def maximum(arr):
    return max(arr)

def average(arr):
    if not arr:
        return 0
    return sum(arr) / len(arr)

def main():
    list1 = [1, 2, 3, 4, 5]
    list2 = [10, 20, 5, 40, 30]
    list3 = [1.5, 2.5, 3.5]

    print(f"Lista 1: {list1}")
    print(f"Doble de Lista 1: {double(list1)}")
    print(f"Máximo de Lista 1: {maximum(list1)}")
    print(f"Promedio de Lista 1: {average(list1)}")
    print("-" * 20)

    print(f"Lista 2: {list2}")
    print(f"Doble de Lista 2: {double(list2)}")
    print(f"Máximo de Lista 2: {maximum(list2)}")
    print(f"Promedio de Lista 2: {average(list2)}")
    print("-" * 20)

    print(f"Lista 3: {list3}")
    print(f"Doble de Lista 3: {double(list3)}")
    print(f"Máximo de Lista 3: {maximum(list3)}")
    print(f"Promedio de Lista 3: {average(list3)}")
    print("-" * 20)

if __name__ == "__main__":
    main()