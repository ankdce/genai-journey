try:
    number = int(input("Enter a number: "))
    print(10/number)
except ValueError:
    print("Invalid input. Please enter a valid integer.")
except ZeroDivisionError:
    print("Division by zero is not allowed. Please enter a non-zero integer.")
finally:
    print("Execution completed.")   