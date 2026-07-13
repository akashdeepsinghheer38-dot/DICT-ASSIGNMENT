# 13. Write a program to find the maximum value in the dictionary 
#marks = {"A": 85, "B": 90, "C": 75, "D": 95} 

def find_max(n):
    maximum=list(n.values())[0]
    for values in n.values():
        if values>maximum:
            maximum=values
    return maximum

marks={"A": 85, "B": 90, "C": 75, "D": 95}

res=find_max(marks)
print("maximum value in the dict is:",res)