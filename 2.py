nums = input("enter diffrent numbers for your list (e.g: 1 5 9 20 33): ")
numbers = [int(x) for x in nums.split()]
n = len(numbers)
for i in range(n):
    for j in range(0, n - i - 1):
        if numbers[j] > numbers[j+1]:
            numbers[j], numbers[j+1] = numbers[j+1], numbers[j]

print("your list is: ", numbers)