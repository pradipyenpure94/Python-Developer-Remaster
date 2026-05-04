"""Word count in sentence"""

s = "python is easy python is powerful"
words = {}
for word in s.split():
    words[word] = words.get(word, 0) + 1

print(words)
