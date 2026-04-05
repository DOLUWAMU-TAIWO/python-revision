#find the longest substrings without repeating characters

#cehck if two strings are anagrams

nums = [1, 2,3,4,5]
seen = set(nums)
print(3 in seen)

arr = [1, 2, 3, 4, 5, 8, 4,4,9]
seen = set()

for i in range(len(arr)):
    if arr[i] in seen:
        print("First repeated is ", arr[i])
        break
    seen.add(arr[i])

















