#แม่สูตรคูณ
number = int(input("ป้อนตัวเลขแม่สูตรคูณ: "))

for i in range(1, 13):
    result = number * i
    print(f"{number} x {i} = {result}")
