# # input as string
# id_1 = input("enter student id (min 19 digit): ")
# name_1 = input("enter student name: ")
# address_1 = input("enter student address: ")

# id_2 = input("enter student id (min 19 digit): ")
# name_2 = input("enter student name: ")
# address_2 = input("enter student address: ")

# # dictionary
# students_detail = {
#     "id_1": id_1,
#     "name_1": name_1,
#     "address_1": address_1
#     "id_2": id_2,
#     "name_2": name_2,
#     "address_2": address_2
# }

# # validation
# print(id_1.isdigit() and len(id_1) >= 19)
# print(name_1.isalpha())
# print(address_1.replace(" ", "").isalnum())

# print(id_2.isdigit() and len(id_2) >= 19)
# print(name_2.isalpha())
# print(address_2.replace(" ", "").isalnum())


# listdata = []

# while True:
#     print("\n1. Registration")
#     print("2. Status")
#     print("3. Exit")

#     choice = int(input("Please select your choice: "))

#     # REGISTRATION
#     if choice == 1:
#         data = {
#             "id": int(input("Enter id: ")),
#             "name": input("Enter name: "),
#             "address": input("Enter address: "),
#             "email": input("Enter email: ")
#         }
#         listdata.append(data)
#         print("Registration successful!")

#     # STATUS CHECK
#     elif choice == 2:
#         user_id = int(input("Please enter your id: "))
#         found = False

#         for i in listdata:
#             if i["id"] == user_id:
#                 print("User Found:")
#                 print("Name:", i["name"])
#                 print("Address:", i["address"])
#                 print("Email:", i["email"])
#                 found = True
#                 break

#         if not found:
#             print("User not found!")

#     # EXIT
#     elif choice == 3:
#         print("EXIT!")
#         break

#     else:
#         print("Invalid choice!")



