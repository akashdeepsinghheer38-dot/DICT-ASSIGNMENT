# 3. Write a program to calculate the sum of both keys and values in the dictionary 
def sum_of_items(n):
    key_count=0
    value_count=0
    for key,values in n.items():
        key_count+=key
        value_count+=values
    return key_count, value_count
d = {1: 1, 2: 2, 3: 3, 4: 4} 

key_total, value_total=sum_of_items(d)
print("sum of key is",key_total)
print("sum of values is:",value_total)