from quick_sort import quick_sort

def random_array(size: int, min_value: int = 0, max_value: int = 100) -> list[int]:
    import random
    return [random.randint(min_value, max_value) for _ in range(size)]

def main() -> None:
    # Replace call with what sorting algorithm you want
    print("=========== QUICK SORT ===========")
    arr = random_array(5, 1, 100)
    print(f"Original array: {arr}")
    arr = quick_sort(arr)
    print(f"Sorted array: {arr}")

if __name__ == "__main__":
    main()