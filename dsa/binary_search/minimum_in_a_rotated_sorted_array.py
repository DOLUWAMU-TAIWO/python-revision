##sorted array rotated at some unknown pivot

##find index of the smalles number in the array


## drop at rotation pointis the pivot


#we have numbers larger thna last elemenet in the array
#we have numbers that are lesser than it

##we have a monotonic patter yes or no transition

## The array is sorted but rotated at an unknown pivot.
## Example: [4,5,6,7,0,1,2]
## The task is to find the INDEX of the smallest element,
## which is also the rotation pivot.

def minimum_in_rotated(arry: list[int]) -> int:

    # Left boundary of the binary search.
    left = 0

    # Right boundary of the binary search (last valid index).
    right = len(arry) - 1

    # Will store the best candidate for the smallest element's index.
    # Starts as -1 meaning "not found yet".
    smallest = -1

    # Binary search continues as long as search interval is valid.
    while left <= right:

        # Midpoint of the current search interval.
        mid = (left + right) // 2

        # Core idea:
        # Compare current value arry[mid] with arry[-1],
        # the last element of the array.
        #
        # In a rotated sorted array, the smallest element always belongs
        # to the "lower sorted half". The lower half contains values
        # that are <= the last element.
        #
        # Therefore, if arry[mid] <= arry[-1], mid is inside the lower half,
        # meaning mid could be the pivot or lies to its left.
        if arry[mid] <= arry[-1]:

            # mid is a candidate for the smallest element's index.
            smallest = mid

            # Continue searching to the left half to see if there is an even
            # smaller index still satisfying the rotation condition.
            right = mid - 1

        else:
            # If arry[mid] > arry[-1], then mid is in the upper half,
            # which contains values that were originally at the front
            # of the sorted array before rotation.
            #
            # The smallest value cannot be in this upper half,
            # so we continue searching in the right half.
            left = mid + 1

    # After the binary search completes, smallest will contain:
    # - the index of the smallest element, OR
    # - -1 if no valid candidate was found (should not occur in valid input).
    return smallest