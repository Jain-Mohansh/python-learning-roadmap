# Sort tuples using lambda.

students = [("Riya", 78), ("Dev", 92), ("Asha", 78)]
ranked = sorted(students, key=lambda student: student[1], reverse=True)

print(ranked)
