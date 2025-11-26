# loop practice
for i in range(1, 6):
    print("Loop number:", i)

# loop thru a list 
names =["Kudzai", "Tari", "John"]
for name in names:
    print("Hello", name)


# Loop through a dictionary
user ={"name": "Kudzai", "age": 24, "city": "Harare"}

for key, value in user.items():
    print(key, ":" , value)

# write to a file ""
with open("users.txt", "w") as file:
    file.write("Kudzai\n")
    file.write("Tari\n")
    file.write("John\n")
print("File written!")

# reading file content
with open("users.txt", "r") as file:
    content = file.read()
    print("File content: ")
    print(content)

import json

data = {
    "users": [
        {"name": "Kuda", "Age": 23},
        {"name": "Taku", "Age": 24},
    ]
}

# save json
with open("data.json", "w") as json_file:
    json.dump(data, json_file, indent=4)

print("JSON saved")

# task 
numbers_list = [1, 3, 5, 6, 7]
even_numbers = []

for numb in numbers_list:
    if numb % 2==0:
        even_numbers.append(numb)
    print(numb)


data1 ={
    "even_numbers": even_numbers
}
with open("even_number.json", "w") as json_file:
    json.dump(data1, json_file, indent=3)
print("Even numbers saved:", even_numbers)

#day 2 challenge 2

users = [
    {"name": "Kudzai", "age": 24},
    {"name": "Tari", "age": -5},
    {"name": "Lindi", "age": None},
    {"name": "Mike", "age": 18},
    {"name": "John", "age": -1},
]

cleaned_users = []

for user in users:
    if user["age"] is not None and user["age"] >=0:
        cleaned_users.append(user)
        
        
        clean_users_data = {
            "cleaned_users":cleaned_users
        }
with  open("clean_users.json", "w") as json_file:
    json.dump(clean_users_data, json_file, indent=4)
    print("Cleaned Users",len(cleaned_users))
    print("Cleaned Users\n", cleaned_users)