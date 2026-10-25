numbers =[1,2,3,4,5]
squares =[number * number for number in numbers]
print(squares)

# You can add a condition:

even_square =[number * number for number in numbers if number % 2 == 0]
print("even Square")
print(even_square)

#A dictionary comprehension creates key-value pairs:

Square_lookup ={number: number * number for number in numbers}
print("Square Lookup Disctionary")
print(Square_lookup)