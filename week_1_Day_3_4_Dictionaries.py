learner = {
    "name": "John Doe",
    "age": 30,
    "week":1,
    "city": "New York"
}

print(f"Learner's Name: {learner['name']}")
print(f"Learner's Age: {learner.get('age')}")

if "day" in learner:
    print(f"Learner's Day: {learner['day']}")
else:
    print("Day information is not available.")

learner["day"] = 3
print(f"Learner's Day after adding : {learner['day']}")
print("loop Begin")
for learn in learner:
    print(f"{learn}: {learner[learn]}")