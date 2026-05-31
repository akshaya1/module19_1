items = {
    "Pizza": ["Garlic Bread", "Soft Drink"],
    "Burger": ["French Fries", "Milkshake"],
    "Pasta": ["Cold Coffee", "Cake"]
}

food = input("Choose Food: ")

if food in items:
    print("You may also like:")
    for item in items[food]:
        print(item)