"""Two sum problem"""


nums = [2, 7, 2, 15, 7]
target = 9
seen = {}

for index, num in enumerate(nums):
    diff = target - num
    if diff in seen:
        print("Indices: ", seen[diff], index)
        break
    seen[num]=index
