class ListNode:
    def __init__(self, val=0, next=None):
        # 'val' stores the node's data
        self.val = val
        # 'next' stores a reference (pointer) to the next node in the list
        self.next = next


class Node:
    def __init__(self,val,next):
        self.val=val
        self.next=next

list =[2,5,6,8,8]


def two_sum(nums: list[int], target: int):

    seen = {}
    ## key is oging index
    ##value is the number
    for i , num in enumerate(nums):


        complement = target - num

        if complement in seen:
            return [seen[complement], i]
        else:
            seen[num] = i

    return 0
def find_the_longest_substring_without_repeating(s :str):
    longest = 0
    seen = set()
    left = 0
    for right in range(len(s)):

        while s[right] in seen:
            seen.remove(s[left])
            left +=1

        seen.add(s[right])

        longest = max(longest , right-left + 1)
    return longest




def middle_of_linked_list(head:ListNode,):
    fast = slow = head

    while fast and fast.next:
        fast = fast.next.next
        slow = slow.next


    return slow.val

def reverse_linked_list(head : Node):
    curr = head
    prev = None

    while curr:

        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev


def binary_search(nums, target):
    left = 0
    right = len(nums)-1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid -1
    return -1

















print(two_sum([2,5,6,7],9))
print(find_the_longest_substring_without_repeating("abcdefga"))
print(find_the_longest_substring_without_repeating("pwwkew"))