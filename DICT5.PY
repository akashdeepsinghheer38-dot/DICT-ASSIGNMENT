#5. Write a program to calculate the total score of all students student_score = {1: 44, 2: 45, 3: 55} 
def count_score(n):
    score_count=0
    for key,values in n.items():
        score_count+=values

    return score_count


stu_score={1: 44, 2: 45, 3: 55}

result=count_score(stu_score)
print("total score of all students is:")
print(result)