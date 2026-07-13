#1. Write a program to calculate the sum of all keys in the dictionary 
# d = {1: 1, 2: 2, 3: 3, 4: 4} 
# sum=0
# for key in d:
#     sum+=key

# print(sum)

def sum(n):
    sum=0
    for key in n:
        sum+=key
    return sum

d={1: 1, 2: 2, 3: 3, 4: 4} 

total=sum(d)
print("sum of keys is:",total)
    