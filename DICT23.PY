#23. Write a program to convert two lists into a dictionary 
#Example: keys = [1, 2, 3], values = ["a", "b", "c"]
def convert_list(n):
    key1 = []
    value2 = []

    for key, value in n.items():
        key1.append(key)
        value2.append(value)

    return key1, value2

dic1 = {
    "name": "Akash",
    "age": 22,
    "city": "Delhi"
}

res = convert_list(dic1)
print(res)