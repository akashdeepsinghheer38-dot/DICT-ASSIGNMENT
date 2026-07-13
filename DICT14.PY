# 14. Write a program to swap keys and values in the dictionary 
#d = {1: "one", 2: "two", 3: "three"}
def swap_dict(n):
    new={}
    for key,values in n.items():
        new[values]=key
    return new

d={1: "one", 2: "two", 3: "three"}

Res=swap_dict(d)
print("new swapped dictt",Res)

