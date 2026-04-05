def longest_continuous(input_list):
    left = 0
    seen = set()
    max_len = 0

    for right in range(len(input_list)):
        # shrink window until duplicate removed
        while input_list[right] in seen:
            seen.remove(input_list[left])
            left += 1

        # add new unique element
        seen.add(input_list[right])

        # update longest window
        max_len = max(max_len, right - left + 1)

    return max_len