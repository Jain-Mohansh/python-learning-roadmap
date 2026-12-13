# safe_devision_calculator using finally
try : 
    num1 = int(input("Enter the First number : "))
    num2 = int(input("Enter the Second number : "))
    print(num1/num2)
except ValueError: print("Please Enter the integer value.")
except ZeroDivisionError : print("Can't devide by zero.")
finally:print("Program execution completed.")