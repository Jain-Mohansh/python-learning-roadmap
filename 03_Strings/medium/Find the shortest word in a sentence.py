# Find the shortest word in a sentence
a = "This is a beautiful sentence"

if not a.strip():
    print('No words found')
else:
    shortest = min(a.split(), key=len)

    print(shortest)
