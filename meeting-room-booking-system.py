#Develop a Python program to book meeting rooms, avoid time conflicts, cancel bookings, and view schedules.
rooms=[]
while True:
	print("1)Book room:")
	print("2)Cancel room:")
	print("3)View all:")
	print("4)Exit:")
	ch=input("Choose:")
	if ch=="1":
		purpose=input("Enter the purpose:")
		start=float(input("Enter the start time:"))
		end=float(input("Enter the end time:"))
		if start>=end:
			print("Invalid times!")
			continue
		conflict=False
		for r in rooms:
			old_start=r[1]
			old_end=r[2]
			if start<=old_end and end>=old_start:
				print("Conflict!!")
				conflict=True
				break
				
		if not conflict:
				rooms.append([purpose,start,end])
	if  ch=="2":
		purpose=input("Enter:")
		for r in rooms:
			if r[0]==purpose:
				rooms.remove(r)
				print("Booking cancelled")
			else:
				print("not found")
	if ch=="3":
		print(rooms)
	if ch=="4":
		print("Thank you!")
		break
