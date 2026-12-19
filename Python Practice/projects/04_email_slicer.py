email = input("Enter your email: ")

at_index = email.index("@")

username = email[:at_index]
domin = email[at_index+1:]

print(f"full email: {email}")
print(f"username: {username}")
print(f"domin: {domin}")
