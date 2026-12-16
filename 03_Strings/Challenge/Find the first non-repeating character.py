# Find the first non-repeating character
a = 'THis is'
for i in a:
    if a.count(i) == 1:
        print(i)
        break
else:
    print('No non-repeating character')
