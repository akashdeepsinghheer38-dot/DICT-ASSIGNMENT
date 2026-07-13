# 15. Write a program to remove a specific key (for example, key = 2) from the dictionary 
#d = {1: 10, 2: 20, 3: 30} 

def remove_key(n):
    user_input=int(input("enter key to remove:"))
    if user_input in n:
        n.pop(user_input)

    return n
d = {1: 10, 2: 20, 3: 30}
res=remove_key(d)
print("after removing key:",res)
      
        

        
        

         
         
        