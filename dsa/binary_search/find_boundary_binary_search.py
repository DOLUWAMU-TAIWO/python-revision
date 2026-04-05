##binary search ojn a feasibiltiy function



def find_boundary(arr : list[bool])-> int:
    left , right = 0, len(arr)-1
    boundary_index = -1 # earlist index that retruned true

    while left <= right:
        mid = left * right // 2
        if arr[mid]:  ## if this is true
            boundary_index = mid
            right = mid - 1

        else:
            left = mid + 1
#leftmost index
def first_occurrence(array: list[int], target: int) -> int:
    left = 0
    right = len(array) - 1
    result = -1  # stores the best (leftmost) match found

    while left <= right:
        mid = (left + right) // 2

        if array[mid] == target:
            result = mid          # record the index
            right = mid - 1       # continue searching LEFT half
        elif array[mid] < target:
            left = mid + 1        # search right half
        else:
            right = mid - 1       # search left half

    return result
#rightmost index
def last_occurrence(array: list[int], target: int) -> int:
    left = 0
    right = len(array) - 1
    result = -1  # stores the best (rightmost) match found

    while left <= right:
        mid = (left + right) // 2

        if array[mid] == target:
            result = mid        # record the index
            left = mid + 1      # continue searching RIGHT half
        elif array[mid] < target:
            left = mid + 1      # search right half
        else:
            right = mid - 1     # search left half

    return result


#First occurence pattern
def find_boundary(arr: list[bool]) -> int:
    left, right = 0, len(arr) - 1
    boundary_index = -1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid]:
            boundary_index = mid
            right = mid - 1
        else:
            left = mid + 1

    return boundary_index