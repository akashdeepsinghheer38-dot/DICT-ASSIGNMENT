# 22. Write a program to update a value in a dictionary if the key exists; otherwise, 
#add the key. 
def update_value(d, key, value):
    if key in d:
        d[key] = value
        print("Value updated successfully.")
    else:
        print("Key does not exist.")

student = {
    "name": "Akash",
    "age": 22,
    "city": "Delhi"
}

update_value(student,"city","mumbai")

print(student)