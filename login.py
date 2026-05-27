import time

correct_username = "admin"
correct_password = "1234"

attempts = 0
max_attempts = 3
lock_time = 10

while True:
    username = input("Enter username: ")
    password = input("Enter password: ")
    if username == correct_username and password == correct_password:
        print("Login successful!")
        break

    else:
        attempts += 1
        print("Incorrect username or password.")

        if attempts >= max_attempts:
            print(f"Too many failed attempts. Try again after {lock_time} seconds.")
            time.sleep(lock_time)
            attempts = 0
        else:
            print(f"Attempts left: {max_attempts - attempts}")