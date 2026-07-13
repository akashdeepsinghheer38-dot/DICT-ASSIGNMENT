# 20. Write a program to count how many values are greater than 50 in a dictionary.
score={
    'aman': 50,
    'akash':60,
    'gourav':70,
    'karan':80

}
count=0
for value in score.values():
    if value>50:
        count+=1
print(count)


