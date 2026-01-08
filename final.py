print("Welcome to the Interactive Personal Data Collector!\n")

name = input("Enter name: ")
age = int(input("Enter age: "))
height = float(input("Enter height: "))
fav = int(input("Enter favourite number: "))

print("\nCollected Information:\n")
print("Name:", name, type(name), id(name))
print("Age:", age, type(age), id(age))
print("Height:", height, type(height), id(height))
print("Favourite Number:", fav, type(fav), id(fav))

print("\nApprox Birth Year:", 2023 - age)
print("\nThank you for using the Personal Data Collector!")
