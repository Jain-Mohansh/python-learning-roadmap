# Filter strings longer than 5 characters.

cities = ["Kota", "Ajmer", "Jaipur", "Udaipur"]
result = filter(lambda city: len(city) > 5, cities)
print(list(result))
