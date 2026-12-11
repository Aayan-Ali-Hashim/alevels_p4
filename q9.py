nums = [1,2,4,6]
operations = [[1,3] , [4,7] , [6,1]]
nums = input( "enter your number")
oldnum = operations[0]
newnum = operations[1]
for i in range(0, len(nums)):
    if nums[i] == oldnum:
        nums[i] = newnum
print(nums)