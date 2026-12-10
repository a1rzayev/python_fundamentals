def register_user(name:str, email:str, password:str):

    if (not name): # if name == None
        return "Name is required"
    
    if ("@" not in email): # also preventing None
        return "Invalid email!"
    
    if (len(password) < 8):
        return "Password is too short!"
    
    return "Registration successful!"

result = register_user("Ali", "ali@gmail.com", "password123")

print(result)