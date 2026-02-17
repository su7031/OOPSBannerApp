#while loop = executes some code WHILE some condition remains true

food=input("Enter your food: ")

while not food=="q":
    print("You did not enter your food")
    food=input("Enter your food: ")
print(f"Hello {food}")

