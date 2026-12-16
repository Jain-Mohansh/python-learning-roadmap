# Display a price using an f-string

products = {"Apple" : 80,
            "Banana" : 45,
            "Mango" : 120}

choice = input("Enter the choice(Apple, Banana, Mango) : ").capitalize()

if choice not in products:
    print('Product not found.')
else:
    print(f"The price of {choice} : ₹{products.get(choice)}")
