# 25. Write a program to check whether all values in a dictionary are unique.
d={
   "a":10,
   "b":20,
   "c":10,
   "d":40
 }
def check_dup(n):
    seen=[]
    for value in n.values():
        if value  in seen:
            return "duplicates found"

        seen.append(value)
    return "all values are unique"
            
print(check_dup(d))       

