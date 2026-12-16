# Check whether a character is a vowel or consonant
a = input('Enter the character : ')
vowel = 'aeiouAEIOU'
if len(a) != 1 or not a.isascii() or not a.isalpha():
    print('Enter one English letter.')
elif a in vowel:
    print(f'{a} is a vowel.')
else:
    print(f'{a} is a consonant')
