#if...else
#score = int(input("กรุณาป้อนคะแนนสอบของคุณ: "))
#print("คะแนนสอบของคุณ =", score)
#print (type(score))

#process
'''
if score < 0 :
    print("คะแนนไม่ถูกต้อง")
elif score >=50:
    print("A")
else:
    print("F")
'''

#Ternary Operator (ลดรูป)
number = int(input("ป้อนตัวเลขของคุณ :"))
print("ตัวเลขของคุณ คือ :",number)

'''
if number%2==0 :
    print("เลขคู่")
else:
    print("เลขคี่")
'''
print("เลขคู่")  if number%2==0 else print("เลขคี่")
print("จบโปรแกรม")
