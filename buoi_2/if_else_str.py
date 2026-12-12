saved_username = "0123456789"
saved_password = "Demo123@"

username = input("Username = ")
password = input("Password = ")

if username == saved_username and password == saved_password:
    print("Login successfully!")
elif username != saved_username and password != saved_password:
    print("Wrong username and password")
elif username != saved_username:
    print("Wrong username")
else:
    print("Wrong password")