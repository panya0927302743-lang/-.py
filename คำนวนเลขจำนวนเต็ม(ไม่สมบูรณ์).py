print("คำนวณจำนวนเต็ม")
a = int(input("ตัวเลขแรก: "))
b = int(input("ตัวเลขสอง: "))
an = input("เครื่องหมาย (+ , - , * , / ): ")
if an == "+":
	print("ผลลัพธุ์ = ", a + b)
elif an == "-":
	print("ผลลัพธุ์ = ", a - b)
elif an == "*":
	print("ผลลัพธุ์ = ", a * b)
elif an == "/":
	if an != 0 :
		print("ผลลัพธุ์ = ", a / b)
	else:
		print("เครื่องหมายผิด")
else:
	print("คุณเขียนผิด")
