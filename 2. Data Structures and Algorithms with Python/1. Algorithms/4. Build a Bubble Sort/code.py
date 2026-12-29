def bubble_sort(arr):
    isSwaps = True

    while(isSwaps == True):
        isSwaps = False
        for i in range(0, len(arr)-1):
            if arr[i] > arr[i+1]:
                isSwaps = True
                temp = arr[i+1]
                arr[i+1] = arr[i]
                arr[i] = temp
    return arr
print(bubble_sort([33, 1, 89, 2, 67, 245]))
