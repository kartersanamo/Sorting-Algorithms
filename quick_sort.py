#
#                Karter Sanamo
#                 Quick Sort
#          Time Complexity - O(n log n)
#          Space Complexity - O(log n)
# 
def quick_sort(arr: list[int]) -> list[int]:
    if (len(arr)) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]
    left   = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right  = [x for x in arr if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)