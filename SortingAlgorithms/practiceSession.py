def selectionSort(arr):
    n = len(arr)
    for i in range(0,n):
        minIndex = i
        for j in range(i+1,n):
            if arr[j] < arr[minIndex]:
                minIndex = j
        arr[i],arr[minIndex] = arr[minIndex] ,arr[i]
arr = [1,4,8,6,5,3,2]
selectionSort(arr)

print(arr)