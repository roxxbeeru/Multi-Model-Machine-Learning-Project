print("Select Project:")
print("1. Iris Classification")
print("2. House Price Prediction")
print("3. Titanic Survival")
print("4. Digit Recognition")
print("5. Movie Recommendation")

choice = int(input("Enter choice: "))

if choice == 1:
    import src.iris
elif choice == 2:
    import src.house_price
elif choice == 3:
    import src.titanic
elif choice == 4:
    import src.digit
elif choice == 5:
    import src.recommender
else:
    print("Invalid choice")