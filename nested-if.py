#nested-if
username = input("Enter username: ")
password = input("Enter password: ")

if username == "member" and password == "1234":
    print("Access granted")

    service = input("Enter service number (1-2): ")

    if service == "1":
        print("ฝากเงิน")
    elif service == "2":
        print("ถอนเงิน")
    else:
        print("ไม่มีบริการ")
else:
    print("ไม่พบผู้ใช้ในระบบ")