print("Login Function designed to authenticate users based on their username and password.")
def login(username, password):
    if username == "admin" and password == "admin123":
        return "Login successful"
    return "Invalid credentials"

print("*"*40)
print("Welcome to the login system....")
print(login("admin", "admin123"))