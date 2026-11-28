users = {}

choice = ""

while choice != "3":

    print("1. Sign Up")
    print("2. Login")
    print("3. Quit")

    choice  = input("Pick a number: ")

    if choice == "1":

        username = input("Create username: ")

        if username in users:
            print("Username already exists")

        else:
            password = input("Create password: ")

            users[username] = password

            print("Account created")


    elif choice == "2":

        username = input("Username: ")
        password = input("Password: ")

        if username in users and users[username] == password:
            print("Access granted")
            break

        else:
            print("Access denied")
