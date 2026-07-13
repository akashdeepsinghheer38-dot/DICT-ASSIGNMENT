#9. Write a program to find all values that start with the letter ‘K’ 
#player = 9. Write a program to find all values that start with the letter ‘K’ 
  
def find_k(n):
    for value in n.values():
        if value.startswith('K'):
            print(value)

player = {7: "Dhoni", 12: "Kohli", 9: "Rohit", 89: "Bumrah"}
find_k(player)