##managing range of avalue
##continueus segments

def sliding_window_fixed(input_list, window_size):
    """
    Implements a fixed-size sliding window over input_list.

    - input_list: list (or string) we slide over
    - window_size: integer specifying how many elements each window covers
    """

    # ------------------------------------------------------------
    # 1. Initialize the first window covering indices [0 : window_size]
    # ------------------------------------------------------------
    window = input_list[0:window_size]

    # This variable stores the best result seen so far (problem-dependent)
    ans = window

    # ------------------------------------------------------------
    # 2. Move a right pointer through the rest of the array
    #    range(window_size, len(input_list)) produces:
    #    window_size, window_size+1, ..., len(input_list)-1
    # ------------------------------------------------------------
    for right in range(window_size, len(input_list)):

        # --------------------------------------------------------
        # 3. Compute the index of the element leaving the window.
        #    Because window size is fixed:
        #    left = right - window_size
        # --------------------------------------------------------
        left = right - window_size

        # --------------------------------------------------------
        # 4. Remove the old left element from the window.
        #    window currently contains `window_size` items.
        # --------------------------------------------------------
        window.remove(input_list[left])

        # --------------------------------------------------------
        # 5. Add the new right element to the window.
        # --------------------------------------------------------
        window.append(input_list[right])

        # --------------------------------------------------------
        # 6. Update the answer (depends on the actual problem).
        #    Here optimal(ans, window) means:
        #    "compare current window with ans and keep the better one".
        # --------------------------------------------------------
        ans = optimal(ans, window)

    # ------------------------------------------------------------
    # 7. Return the best result after scanning all windows
    # ------------------------------------------------------------
    return ans