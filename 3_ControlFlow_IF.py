age = input("Please enter your age: ")
if(not age.isdigit()):
    print("Invalid input. Please enter a numeric value.")
else:
    age_number = int(age)
    if age_number < 18:
        print("You are a minor.")
    else:
        print("You are an adult.")

        