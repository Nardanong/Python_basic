#โปรแกรมตัดเกรดนักเรียนตามคะแนนที่ได้รับ
score = int(input("กรุณาใส่คะแนนของคุณ: "))
print("คะแนนของคุณคือ: " + str(score))
grade = None

#process
if score >= 80 and score <= 100:
    grade = 'A'
elif score >= 70 and score < 79:
    grade = 'B' 
elif score >= 60 and score < 69:
    grade = 'C'
elif score >= 50 and score < 59:
    grade = 'D'
else:
    grade = 'N (Invalid Score)'

#output
print("เกรดของคุณคือ: " + grade)