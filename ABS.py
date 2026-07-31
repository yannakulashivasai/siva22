from auth import register, login, admin_login

print("=" * 50)
print("     APPOINTMENT BOOKING SYSTEM")
print("=" * 50)

while True:

    print("\n===== MAIN MENU =====")
    print("1. Register")
    print("2. Login")
    print("3. Admin Login")
    print("4. Exit")

    choice = input("Enter your choice : ")

    if choice == "1":
        register()

    elif choice == "2":
        login()

    elif choice == "3":
        admin_login()

    elif choice == "4":
        print("Thank You for Using Appointment Booking System")
        break

    else:
        print("Invalid Choice!")