connection = True
current_connection = False

saved_username = "Alex"
current_username = "Alex"

while current_connection !=  connection:
    print("connecting")
    
    if current_username == saved_username:
        current_connection = True

print("connected")