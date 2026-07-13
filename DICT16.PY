# 16. Write a program to count the frequency of each character in a string using a dictionary. 
#Example: "banana"

def check_frequency(n):

    d={}
    for ch in n:
        if ch in d:
            d[ch]+=1
        else:
            d[ch]=1
    return d
text=input("enter any text:")
res=check_frequency(text)
print(res)
