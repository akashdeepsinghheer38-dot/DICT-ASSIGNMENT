# 17. Write a program to create a dictionary where keys are numbers from 1 to 5 and 
#values are their squares. 

def create_dict():
    di1={}

    for key in range(1,6):
        di1[key]=key**2

    return di1

res=create_dict()
print(res)

        