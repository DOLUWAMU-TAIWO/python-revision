def longest_substring_set(s: str) -> int:
    # Set storing the current unique characters inside the window.
    # Membership checks are O(1).
    seen = set()

    # Tracks the maximum window length found so far.
    longest = 0

    # Left boundary index of the sliding window.
    left = 0

    # Right boundary expands the window from index 0 to end.
    for right in range(len(s)):

        # If the new character already exists in the window,
        # the window violates the "no repeating characters" rule.
        # Therefore shrink the window from the left until the duplicate is removed.
        while s[right] in seen:
            # Remove the leftmost character from the window.
            seen.remove(s[left])
            # Move the left boundary rightward.
            left += 1

        # After duplicates are removed, add the new character to the window.
        seen.add(s[right])

        # Current window length = number of characters between left and right inclusive.
        current_length = right - left + 1

        # Update the maximum length seen so far.
        longest = max(longest, current_length)

    # Return the length of the longest valid substring.
    return longest

from collections import defaultdict

def longest_substring_defaultdict(s: str) -> int:
    # Tracks maximum substring length found so far.
    longest = 0

    # Left boundary index of sliding window.
    left = 0

    # Dictionary storing frequency of each character in the window.
    # defaultdict(int) gives 0 for missing characters.
    counter = defaultdict(int)

    # Right boundary expands the window.
    for right in range(len(s)):

        # Add the new character and increase its count.
        counter[s[right]] += 1

        # If this character appears more than once,
        # the window is invalid (duplicate found).
        # Shrink from the left until frequency <= 1.
        while counter[s[right]] > 1:
            counter[s[left]] -= 1
            left += 1

        # Compute current valid window size and update max.
        longest = max(longest, right - left + 1)

    return longest