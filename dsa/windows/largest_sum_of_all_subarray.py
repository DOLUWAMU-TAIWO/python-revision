def largest_sum_of_all_subarray(nums: list[int], k: int) -> int:
    # initial window sum
    window_sum = sum(nums[:k])
    largest = window_sum

    for right in range(k, len(nums)):
        left = right - k
        window_sum -= nums[left]     # remove outgoing
        window_sum += nums[right]    # add incoming
        largest = max(largest, window_sum)

    return largest