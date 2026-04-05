nums = [0,11,7,2]
target = 9
##we try to return index of the num
## we sttore the num with index as the value and the number as the key
## when looping we know we have found 2 that match when the target - the current num is equal to something in the hashmap
## we will call this complement complement = target -num[i]

seen = {}

for i , num in enumerate(nums):
    complement = target - num
    if complement in seen:
        print(seen[complement] ,i)


    else:
        seen[num] = i
