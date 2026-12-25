print("Login Function designed to authenticate users based on their username and password.")
def login(username, password):
    print("Checking credentials...")
    if username == "admin" and password == "admin123":
        return "Login successful"
    return "Invalid credentials"

print("Change made in Login_Page")
print("*"*50)
print("#"*40)
print("Welcome to the login system of Ahmad's world")
print(login("admin", "admin123"))
print("End..End...")
