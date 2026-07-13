#4. Create an empty dictionary called user_data. 
#Allow the user to enter key-value pairs until they choose to stop. 
#Print the final dictionary.

def create_dict():
    user_data={}
    while True:
        key=input("enter any name:")
        value=int(input("enter any number:"))
        
        user_data[key]=value

        choice=input("do you want to add another key value?")
        if choice.lower()=="no":
            break

    return user_data

result=create_dict()
print("dictionary:")
print(result)
