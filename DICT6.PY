# 6. Write a program to separate odd and even keys from a dictionary. 
# Also count the total number of odd keys and even keys. 
def odd_even_keys(d):
    odd_count = 0
    even_count = 0

    print("Odd Keys:")
    for key in d:
        if key % 2 != 0:
            print(key)
            odd_count += 1

    print("\nEven Keys:")
    for key in d:
        if key % 2 == 0:
            print(key)
            even_count += 1
    print("\nTotal Odd Keys:",odd_count)
    print("Total Even Keys:",even_count)

numbers = {
    1: "One",
    2: "Two",
    3: "Three",
    4: "Four",
    5: "Five",
    6: "Six",
    7: "Seven",
    8: "Eight",
    9: "Nine",
    10: "Ten"
}

odd_even_keys(numbers)
