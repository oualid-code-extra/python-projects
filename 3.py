numbres = input("enter your list of numbers: ")
nums = [int(y) for y in numbres.split()]
n = len(nums)
for i in range(n):
    for j in range(0, n-i-1):
        if nums[j] > nums[j+1]:
            nums[j+1], nums[j] = nums[j], nums[j+1]
print(nums)
    