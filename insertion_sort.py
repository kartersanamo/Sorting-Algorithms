#
#               Karter Sanamo
#               Insertion Sort
#           Time Complexity - O(n^2)
#           Space Complexity - O(1) 
#
def insertion_sort(arr) -> None:
    n = len(arr)

    for i in range(1, n):
        key = arr[i]
        j = i - 1

        while (j >= 0) and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key