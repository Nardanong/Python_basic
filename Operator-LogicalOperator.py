#ตัวดำเนินการทางตรรกศาสตร์
username=input("ป้อนชื่อผู้ใช้ :")
password=input("ป้อนรหัสผ่าน :")

#ตัวอย่าง ตัวดำเนินการ and
'''
if username=="admin" and password=="1234":
    print("ยินดีต้อนรับเข้าสู่ระบบ")
else:
    print("ข้อมูลไม่ถูกต้อง")
'''

#ตัวอย่าง ตัวดำเนินการ or
'''
if username=="kong" or password=="1234":
    print("ยินดีต้อนรับเข้าสู่ระบบ")  
else:
    print("ข้อมูลไม่ถูกต้อง")
'''
#ตัวอย่าง ตัวดำเนินการ not
if not username=="admin":
    print("ยินดีต้อนรับเข้าสู่ระบบ")  
else:
    print("ข้อมูลไม่ถูกต้อง")