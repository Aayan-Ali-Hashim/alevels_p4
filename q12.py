# nums = [2,3,4,5,10,15]
# largenum = 15
# secondlargenum = 0
# for i in range(len(nums)):
#     if i in nums < largenum :
#         i = secondlargenum
# print(secondlargenum)
nums = [2,10,20,40]
largenum = nums[0]
secondlargenum = ""
for i in range(len(nums)):
    if nums[i] > largenum : 
        secondlargenum = largenum
        largenum = nums[i]
        print(largenum)


    
