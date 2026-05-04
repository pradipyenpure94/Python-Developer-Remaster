"""Group Anagrams"""

words = ["eat", "tea", "tan", "ate"]
groups = {}

for word in words:
    key = "".join(sorted(word))
    groups.setdefault(key,[]).append(word)
print(groups)
