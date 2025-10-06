def selectionSort(arr):
    n = len(arr)
    for i in range(0,n):
        minIndex = i
        for j in range(i+1,n):
            if arr[minIndex] > arr[j]:
                minIndex = j
        arr[i],arr[minIndex] = arr[minIndex],arr[i]
    return arr


arr = [12,23,89,67,354,56,67]
print(selectionSort(arr))

