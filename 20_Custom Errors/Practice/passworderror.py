# Create a custom exception for the wrong password

class invalidpassworderror(Exception):
    pass

password = "admin123"

user_pass= input("Enter the password : ")

if user_pass == password:
    print("Logging in...")
else : 
    raise invalidpassworderror("invalid password! Please try again..")