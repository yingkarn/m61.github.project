# โปรแกรมคำนวณ BMI

weight = float(input("กรุณากรอกน้ำหนัก (กิโลกรัม): "))
height = float(input("กรุณากรอกส่วนสูง (เมตร): "))

if height <= 0:
    print("ส่วนสูงต้องมากกว่า 0")
else:
    bmi = weight / (height ** 2)

    print(f"\nค่า BMI ของคุณ = {bmi:.2f}")

    if bmi < 18.5:
        print("ผลการแปล: น้ำหนักน้อย")
    elif bmi < 23:
        print("ผลการแปล: น้ำหนักปกติ")
    elif bmi < 25:
        print("ผลการแปล: น้ำหนักเกิน")
    elif bmi < 30:
        print("ผลการแปล: โรคอ้วนระดับ 1")
    else:
        print("ผลการแปล: โรคอ้วนระดับ 2")