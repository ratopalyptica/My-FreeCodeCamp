def selection_sort(arr):
    for i in range(len(arr)):
        smallest = arr[i]
        smallest_index = i
        for l in range(i+1, len(arr)):
            if smallest > arr[l]:
                smallest = arr[l]
                smallest_index = l
        
        if smallest != arr[i]:
            temp = arr[i]
            arr[i] = arr[smallest_index]
            arr[smallest_index] = temp

    return arr

print(selection_sort([33, 1, 89, 2, 67, 245]))
