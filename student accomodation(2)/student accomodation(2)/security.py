from werkzeug.security import generate_password_hash

hashed_pw = generate_password_hash("student_password_123")

students.insert_one({
    "student_id": "S101",
    "password": hashed_pw
})


# from werkzeug.security import check_password_hash

# input_id = input("Enter Student ID: ")
# input_password = input("Enter Password: ")

# user = students.find_one({"student_id": input_id})

# if user and check_password_hash(user["password"], input_password):
#     print("Login successful")
# else:
#     print("Invalid student ID or password")
