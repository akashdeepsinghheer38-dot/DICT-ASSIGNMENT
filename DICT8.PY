#8. Write a program to extract alternate key-value pairs from the dictionary 
#player = {7: "Dhoni", 12: "Kohli", 9: "Rohit", 89: "Bumrah"} 
def alt_key(n):
    new=list(n.items())
    for key in range(0,len(n),2):
        print(new[key])
                     


player={7: "Dhoni", 12: "Kohli", 9: "Rohit", 89: "Bumrah"}
alt_key(player)