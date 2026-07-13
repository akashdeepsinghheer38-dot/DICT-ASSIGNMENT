#7. Write a program to find the greatest key in the dictionary 
#player = {7: "Dhoni", 12: "Kohli", 9: "Rohit", 89: "Bumrah"} 
def find_great(n):
    greatest=0
    for key in n:
        if key>greatest:
            greatest=key
    return greatest
        
player={7: "Dhoni", 12: "Kohli", 9: "Rohit", 89: "Bumrah"}

result=find_great(player)
print("greatest key is:",result)

