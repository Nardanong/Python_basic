# แม่สูตรคูณแบบกำหนดช่วง

start=int(input("แม่สูตรคูณเริ่มต้น: "))
end=int(input("แม่สูตรคูณสิ้นสุด: "))

for number in range(start, end + 1): #2, 11+1 = 12
    print(f"สูตรคูณแม่ {number}:")
    print("-------------------------")
    for i in range(1, 13): #1-12
        result = number * i
        print(f"{number} x {i} = {result}")
    print()  # เพิ่มบรรทัดว่างระหว่างแม่สูตรคูณแต่ละชุด