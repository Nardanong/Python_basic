#หาผลรวมของตัวเลข 5 จำนวน

total = 0

for i in range(1,6):
    number = int(input(f"ป้อนตัวเลขที่ ลำดับที่ {i}: "))
    total += number

print(f"ผลรวมของตัวเลขทั้ง 5 จำนวน คือ {total}")