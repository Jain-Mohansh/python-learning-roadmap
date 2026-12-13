# file handling using exception handling and finally keyword
try : 
    with open("file.txt", "r") as file:
        print(file.read())

except FileNotFoundError:
    print("File not found, Please make a file first")

finally : print("Program exexution complete !")
