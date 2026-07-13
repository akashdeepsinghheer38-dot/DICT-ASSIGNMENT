#2. Write a program to calculate the sum of all values in the dictionary 
def sum_of_values(n):
    total=0
    for i in n:
        total+=i

    return total
d = {1: 1, 2: 2, 3: 3, 4: 4} 

result=sum_of_values(d)
print("sum of values is",result)
