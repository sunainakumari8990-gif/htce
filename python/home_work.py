
# listdata=[]
# while True:
#     print("1. registration ")
#     print("2. check status ")
#     print("3. exit ")

#     choice=int(input("please select your choice: "))
#     #   ----REGSTRATION----
#     if choice==1:

#         data={
#         "id":int(input("enter id: ")),
#         "name":input("enter name: "),
#         "address":input("enter address: "),
#         "email":input("enter email: ")
#         }
#         listdata.append(data)
#         print("Regstrstion successful!")

# #   ----STATUS CHECK----
#     elif choice==2:
#         user_id=input("please enter your id: ")
#         found = False

#         for i in listdata:
#             if i["id"] == int(user_id):
#                 print(f"----{i['id']}----")
#                 print(f"name - {i['name']}")
#                 print(f"address - {i['address']}")
#                 print(f"email - {i['email']}")
#                 found = True
#                 break

#         if not found:
#             print("User not found!")

# #   ----EXIT----
#     elif choice==3:
#         print("EXIT!")
#         break
    
#     else:
#         print("invalid choice! ")

        

        
def user_input():
    name=input("enter your name: ")
    id=input("enter your id: ")
    
    return name,id

def user_output():
    data=user_input()
    print(data)

user_output()







