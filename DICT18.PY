# 18. Write a program to find the total number of items in the dictionary 
#d = {"apple": 5, "banana": 7, "cherry": 3}

def count_items(n):
    d1={}

    for key in n:
        if key in d1:
            d1[key]+=1

        else:
            d1[key]=1

    return d1
text=input("enter any text:") 
res=count_items(text)
print(res)