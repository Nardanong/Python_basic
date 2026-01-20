#Match Statement
service = input("ป้อนหมายเลขบริการ (1-4): ")

match service:
    case "1":
        print("ฝากเงิน")
    case "2":
        print("ถอนเงิน")
    case "3":
        print("โอนเงิน")
    case "4":
        print("ตรวจสอบยอดเงิน")
    case _:
        print("ไม่มีบริการ")   
