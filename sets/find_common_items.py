"""Find common elements"""
a = [1, 2, 3]
b = [2, 3, 4]

common_elements = list(set(a) & set(b))
print(f"Common elements: {common_elements}")
