# 19. Write a program to sort a dictionary by its keys 
d = {3: "three", 1: "one", 2: "two"}
d2={}
r=sorted(d)
print(r)
for i in r:
    if i in d:
        d2[i]=d[i]

print(d2)
        