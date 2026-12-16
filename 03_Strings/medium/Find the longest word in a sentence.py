# Find the longest word in a sentence
a = "This is a beautiful sentence"

if not a.strip():
    print('No words found')
else:
    longest = max(a.split(), key=len)

    print(longest)
