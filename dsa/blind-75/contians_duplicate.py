def at_least_twice(nums)-> bool:
     seen = set()

     for num in nums:


         if num in seen:
             return True

         seen.add(num)
     return False


print(at_least_twice([1,2,3,4,6,1]))