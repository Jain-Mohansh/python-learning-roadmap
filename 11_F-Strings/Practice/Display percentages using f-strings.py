# Display percentages using f-strings

marks = float(input("Enter Your Marks : "))
total = float(input("Enter Total Marks : "))

if total <= 0 or not 0 <= marks <= total:
    print('Check your marks and total.')
else:
    percentage = (marks / total) * 100

    print(f"Your Marks : {marks}/{total}")
    print(f"Percentage : {percentage:.2f}%")
