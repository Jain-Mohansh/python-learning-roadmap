# Find the most frequent character
a = "programming"

if not a:
    print('No characters found')
else:
    most_frequent = max(a, key=a.count)

    print(most_frequent)
