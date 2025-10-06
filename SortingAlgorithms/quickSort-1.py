def partition(array, lb, ub):
    # Choose the first element as the pivot
    pivot = array[lb]
    start = lb + 1
    end = ub

    while True:
        # Move the start index forward while elements are <= pivot
        while start <= end and array[start] <= pivot:
            start += 1

        # Move the end index backward while elements are > pivot
        while start <= end and array[end] > pivot:
            end -= 1

        # If start is still less than end, swap elements
        if start < end:
            array[start], array[end] = array[end], array[start]
        else:
            break

    # Finally, place the pivot in the correct position (swap with array[end])
    array[lb], array[end] = array[end], array[lb]
    return end  # Return the pivot's final position

def quickSort(array, start, end):
    if start >= end:
        return  # Base case: array with 1 or 0 elements is already sorted

    # Partition the array and get the pivot index
    k = partition(array, start, end)

    # Recursively apply quick sort to the left and right parts
    quickSort(array, start, k - 1)  # Left of pivot
    quickSort(array, k + 1, end)    # Right of pivot

# Sample data
data = [10, 6, 11, 8, 12, 2, 9, 15]


# Define the bounds
lb = 0
ub = len(data) - 1

# Before sorting
print("Before sorting:", data)

# Perform quick sort
quickSort(data, lb, ub)

# After sorting
print("After sorting:", data)
