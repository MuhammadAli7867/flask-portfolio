def signup():

    username = input("Enter New Username: ")
    password = input("Enter New Password: ")

    with open("user.txt","a") as file:
        file.write(username + "," + password + "\n")

    print("Signup Succesfull")

def login():

    username = input("Enter Username: ")
    password = input("Enter Password: ")
     
    with open("user.txt", "r") as file:
        users = file.readlines()

    for user in users:
        saved_user , saved_pass = user.strip().split(",")

        if saved_user==username and saved_pass==password:

            print("Login Successfull")
            return
    print ("Invalid Credentials")
    

while True:
        print("\n----- LOGIN SYSTEM -----")
        print("1: SIGN UP ")
        print("2: LOGIN ")
        print("3: EXIT ")

        
        choice = (input("Enter Option(1-3): "))

        if choice == "1":
          signup()

        elif choice == "2":
            login()

        elif choice == "3":
            print("System Closed")
            break
        
        else:
            print("INVALID CHOICE")