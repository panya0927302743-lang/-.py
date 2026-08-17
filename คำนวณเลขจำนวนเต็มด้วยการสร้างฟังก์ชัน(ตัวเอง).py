def math():
	integer = int(input("ตัวเลขที่1: "))
	integer_2 = int(input("ตัวเลขที่2: "))
	integer_3 = input("เลือก + -  × / : ")
	if integer_3 == "+":
		print(f"ผลลัพธ์ุ {integer + integer_2}")
	elif integer_3 == "-":
		print(f"ผลลัพธุ์ {integer - integer_2}")
	elif integer_3 == "×":
		print(f"ผลลัพธุ์ {integer * integer_2}")
	elif integer_3 == "/":
		print(f"ผลลัพธุ์ {integer / integer_2}")
	else:
		print("คุณใส่อะไรผิดพลาดรึเปล่า")
math()