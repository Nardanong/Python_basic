#หาผลรวมของตัวเลขไม่จำกัดจำนวน
#While loop

total = 0

while True:
    user_input = input("ป้อนตัวเลขที่ต้องการบวก (พิมพ์ 'exit' เพื่อออก): ")
    if user_input.lower() == "exit":
        break
    total += int(user_input)

print(f"ผลรวมของตัวเลขทั้งหมด คือ {total}")