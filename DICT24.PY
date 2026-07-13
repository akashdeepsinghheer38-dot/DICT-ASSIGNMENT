# 24. Write a program to remove duplicate values from a dictionary.
d={
    'name':["akash","aman","amar","akash","aman"],
    'age':[22,26,28,22,26]
}
def rem_dup(n):
    result={}
   
    for key,values in n.items():
        unique=[]
        for value in values:
            if value not in unique:
                unique.append(value)
        result[key]=unique
    return result
print(rem_dup(d))