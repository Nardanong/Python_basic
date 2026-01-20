# การเชื่อมสตริง (String Concatenation)

first_name = "สมชาย"
last_name = "ใจดี"

full_name = first_name + " " + last_name
print("ชื่อเต็ม:", full_name)

age = 30
age_statement = full_name + " อายุ " + str(age) + " ปี"
print(age_statement)

# การใช้ string-threeDoubleQuote
address="""
123 หมู่ 4
ถนนสุขสวัสดิ์
แขวงบางจาก เขตพระประแดง 
สมุทรปราการ 10130
"""
print("ที่อยู่: ", address)

# การใช้ string-formatString (f-string) int+string
year_of_birth = 1994
message = f"{full_name} เกิดในปี พ.ศ. {year_of_birth + 543}"
print(message)

salary = 55000
salary_statement = f"{full_name} มีเงินเดือน {salary:.2f} บาท"
print(salary_statement)

# การเข้าถึง String แบบกำหนดช่วง slice string
sample_string = "ไทยนี้้รักสงบ แต่ถึงรบไม่ขลาด"
print("ตัวอักษรตัวที่ 1-4:", sample_string[0:4])  # ตัวอักษรตัวที่ 1-4
print("ตัวอักษรตัวที่ 5-10:", sample_string[4:10])  # ตัวอักษรตัวที่ 5-10
print("ตัวอักษรตัวที่ 1-6:", sample_string[:6])  # ตัวอักษรตัวที่ 1-6
print("ตัวอักษรตัวที่ 7-12:", sample_string[6:])  # ตัวอักษรตัวที่ 7-12

#ฟังก์ชั่นจัดการ string
text = "  Python Programming Language  "
print("ต้นฉบับ:", repr(text))

print("ลบช่องว่างข้างหน้าและข้างหลัง:", repr(text.strip()))   
print("แปลงเป็นตัวพิมพ์ใหญ่:", text.upper())
print("แปลงเป็นตัวพิมพ์เล็ก:", text.lower())
print("นับจำนวนคำว่า 'a':", text.count('a'))
print("ค้นหาตำแหน่งคำว่า 'Programming':", text.find('Programming'))

# ตรวจสอบคำขึ้นต้น
name = "รต.สมชาย ใจดี"

if name.startswith("นาย"):
    print("เป็นชาย")
elif name.startswith("นาง"):
    print("เป็นหญิง")
else:
    print("มีคำนำหน้าชื่ออื่นๆ")
'''
# ตรวจสอบคำลงท้าย
month=input("ป้อนชื่อเดือน: ")

if month.endswith("คม"):
    print("เป็นเดือนที่มี 31 วัน")
elif month.endswith("ยน"):
    print("เป็นเดือนที่มี 30 วัน")
'''

# ค้นหาตำแหน่งคำในสตริง
sentence = "ประเทศไทยมีความหลากหลายทางวัฒนธรรม"
print(sentence.find("วัฒนธรรม"))  # คืนค่าตำแหน่งเริ่มต้นของคำที่ค้นหา
print(sentence.count("า"))  # นับจำนวนครั้งที่ตัวอักษรปรากฏในสตริง

# Replace string
original_text = "ฉันรักการเขียนโปรแกรมด้วยภาษา Python"
modified_text = original_text.replace("Python", "JavaScript")
print("ต้นฉบับ:", original_text)
print("แก้ไขแล้ว:", modified_text)

# ลบช่องว่าง ออกจากสตริง หน้าและหลัง
raw_string = "   สวัสดีชาวโลก!   "
print(len(raw_string))

cleaned_string = raw_string.strip() # strip ลบช่องว่างข้างหน้าและข้างหลัง

print("ต้นฉบับ:", repr(raw_string))   
print("ลบช่องว่างข้างหน้าและข้างหลัง:", repr(cleaned_string))

#จัดฟอร์แมตต์สตริง แทนที่ด้วยค่า
text="ฉันชื่อ {0} อายุ {1} ปี".format("สมชาย", 30)
print(text)
#หรือ
text_new="ฉันชื่อ {} อายุ {} ปี".format("สมชาย", 30) #ใช้แบบไม่ระบุ index
print(text_new)