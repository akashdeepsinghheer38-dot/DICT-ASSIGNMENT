# 11. Write a program to check whether a given key exists in the dictionary d = {1: 100, 2: 200, 3: 300}
def check_key(n):
    find=int(input("enter any key:"))
    for key in n:
        if key==find:
            print("True")
        return
    print("False")
d = {1: 100, 2: 200, 3: 300}

check_key(d)

