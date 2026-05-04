"""First repeating element"""


nums = [1, 2, 3, 2, 4]
seen = set()
for num in nums:
    if num in seen:
        print(f"First repeating element: {num}")
        break
    seen.add(num)
