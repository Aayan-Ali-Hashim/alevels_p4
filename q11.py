# Given a list of numbers, count how many times each number appears.
numbers = [4,4,6,2,7,8,9,9,9,3]
numcount = 0 
num = 9
for i in range(len(numbers)):
    if numbers[i] == num :
        numcount = numcount + 1
print(numcount)