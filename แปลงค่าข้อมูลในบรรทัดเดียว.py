print("กรอกชื่อ ส่วนสูง ความเร็ว: ")
name = "สไปร์ท"
index = input()
number = 169
speed = 10.5
name, number, speed = index.split()
number = int(number)
speed = float(speed)
print(f"ชื่อ {name} ส่วนสูง {number} ความเร็ว {speed}")