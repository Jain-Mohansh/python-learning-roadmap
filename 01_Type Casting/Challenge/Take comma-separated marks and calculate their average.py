# Take comma-separated marks and calculate their average
marks = input('Enter your marks (using ",") : ' )
try:
    marks_list = [int(i) for i in marks.split(',')]
except ValueError:
    print('Enter whole numbers separated by commas.')
else:
    print(marks_list)
    average = sum(marks_list)/len(marks_list)
    print('average = ' ,average)
