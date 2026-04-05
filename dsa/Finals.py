services= ["prometheus", "bird", "homed", "nginx"]
cmd = ["launchctl", "list"]

library = {
    "love" : "tales of yonder",
    "action" : "gracious sword"
}

print(cmd[1])

extract= library["love"]
print(extract)



def two_sum(nums, target):
    seen = {}
    for i , num  in enumerate(nums):
        complement = target - num
        if complement in seen:
            print(seen[complement], i)
        else:
            seen[num] = i


print(two_sum([2,5,6,7,5],9))


##binary trees
### find a vlaue in a sorter array

def bt(nums, target):
    left = 0
    right = len(nums)- 1

    while left < right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid]  < target:
            left = mid



