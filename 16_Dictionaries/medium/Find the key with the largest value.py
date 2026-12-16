# Find the key with the largest value

marks = {"Rahul": 85, "Priya": 92, "Amit": 78, "Neha": 92}

if marks:
    largest = max(marks.values())
    for name, score in marks.items():
        if score == largest:
            print(name, ":", score)
else:
    print("Dictionary is empty.")
