# Print the greeting only when this file runs directly.

def greet(name):
    return "Namaste, " + name + "!"


if __name__ == "__main__":
    print(__name__)
    print(greet("Riya"))
