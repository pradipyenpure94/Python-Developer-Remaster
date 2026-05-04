"""Find key with max. value"""

d = {"a": 210, "b": 25, "c": 115}

max_key_val = max(d.items(), key=lambda x: x[1])
print(max_key_val)
