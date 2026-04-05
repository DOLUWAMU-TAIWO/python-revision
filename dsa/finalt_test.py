def run_length_encoding(s: str):
    count = 1
    result = ""

    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            count += 1
        else:
            result += str(count) + s[i - 1]
            count = 1

    # Add the final run
    result += str(count) + s[-1]

    return result

def sortedSquares(nums):
    left = 0
    right = len(nums)-1

    while left < right:
        if (nums[left]** 2 ) > (nums[right]**2):


