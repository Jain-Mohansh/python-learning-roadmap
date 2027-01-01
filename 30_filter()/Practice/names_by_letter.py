# Filter names beginning with a particular letter.

names = ["Asha", "Dev", "aman", "Riya"]
letter = "A"

matches = filter(lambda name: name.lower().startswith(letter.lower()), names)
print(list(matches))
