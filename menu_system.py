def scan_network():
	print("scanning the network for dvices ")
	print("admin logged out at 12:30am ")
	print("unauthorised access attempt ")
	print("fire wall status: ACTIVE")
def view_logs():
	print("viewing system logs....")
	print("10 usrs wated to hack the system")
	print("something must be done immediately")
def exit_program():
	print("exiting ... Good bye. ")
	exit()
def show_menu():
	print("1. MENU SYSTEM ....")
	print("2. SCAN NETWORK ")
	print("3. EXIT")
while True:
	show_menu()
	choice = input("select an option (1 - 3)")
	if choice == "1":
		scan_network()
	elif choice == "2":
		view_logs()
	elif choice == "3":
		exit_program()                                                                                                                                                                                                                              
else:
		print("you chose an invalid option, please try again later")
