def insertion_sort(arr):
    for i in range(len(arr)):
        if i == 0:
            continue

        a = i - 1
        b = i
        while arr[a] > arr[b] and a >= 0:
            temp = arr[a]
            arr[a] = arr[b]
            arr[b] = temp
            a -= 1
            b -= 1
        
    return arr

print(insertion_sort([33, 1, 89, 2, 67, 245]))