items = ['apple', 'banana', 'apple', 'cherry', 'apple']
freq = {}
for i in items:
    freq[i] = freq.get(i, 0) + 1
print(freq)
