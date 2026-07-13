# 21. Write a program to find the key with the highest value in a dictionary.
def find_key_value(n):
    max_key=None
    max_value=0
    for key,values in n.items():
        if values>max_value:
            max_value=values
            max_key=key
    return max_key

score={
    'aman': 50,
    'akash':60,
    'gourav':70,
    'karan':80

}
res=find_key_value(score)
print(res)
   
