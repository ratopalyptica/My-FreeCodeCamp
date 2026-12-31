def quick_sort(arr):
    if arr is None or len(arr) <= 1:
        return arr or []

    pivot = arr[0]

    lt = [item for item in arr if item < pivot]
    eq = [item for item in arr if item == pivot]
    gt = [item for item in arr if item > pivot]

    return quick_sort(lt) + eq + quick_sort(gt)


print(quick_sort([20, 3, 14, 1, 5]))