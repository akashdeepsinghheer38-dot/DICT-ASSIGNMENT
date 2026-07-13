# 12. Write a program to find the minimum value in the dictionary 
#marks = {"A": 85, "B": 90, "C": 75, "D": 95} 
def find_min(n):
    minimum = list(n.values())[0]

    for value in n.values():
        if value < minimum:
            minimum = value

    return minimum

marks = {"A": 85, "B": 90, "C": 75, "D": 95}

res = find_min(marks)
print("Minimum value is:", res)