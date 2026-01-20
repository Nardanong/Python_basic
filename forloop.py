#For Loop มี 3 รูปแบบ

#1. For Loop แบบแรก จะเริ่มนับรอบที่ 0 ถึง 4
for counter in range(5):
    print("Hello :" + str(counter))

#2. For Loop แบบที่สอง จะเริ่มนับรอบที่ 1 ถึง 5
for counter in range(1, 5):
    print("Hello :" + str(counter))

#3. For Loop แบบที่สาม จะเริ่มนับรอบที่ 1 ถึง 9 โดยเพิ่มทีละ 2
for counter in range(1, 10, 2): #start, stop, step
    print("Hello :" + str(counter))