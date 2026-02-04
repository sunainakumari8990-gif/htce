# #   ---1---
# """   student i d search   """
# students=[
# {"id":101, "name":"sunaina"},
# {"id":102, "name":"kriti"}
# ]

# search_id=int(input("enter your id: "))
# found = False
# for i in students:
#     if i["id"]==search_id:
#         print("student found: ",i["name"])
#         found = True
#         break

# if not found:
#     print("student not found!")


# #   ---2---
# """   MOBILE NUMBER VARIFICATION   """
# numbers = ["9876", "1234", "5555"]
# check =int(input("ENTER YOUR NUMBR!"))
# found = False

# for n in numbers:
#     if n == check:
#         print("Number verified")
#         found = True
#         break

# if not found:
#     print("Invalid number")


##   ---3---
# """    PRUDUCT AVAILABILITY   """
# products = ["Rice", "Sugar", "Oil"]
# item = "Oil"
# found = False

# for p in products:
#     if p == item:
#         print("Product available")
#         found = True
#         break

# if not found:
#     print("Out of stock")


##   ---4---
# """   EMAIL CHECK IN DATABASE   """
# emails = ["a@gmail.com", "b@gmail.com"]
# user_email = "c@gmail.com"
# found = False

# for e in emails:
#     if e == user_email:
#         print("Email exists")
#         found = True
#         break

# if not found:
#     print("New user")


##   ---5---
# """   ATM PIN VALIDATION   """
# pins = ["1111", "2222", "3333"]
# pin = "2222"
# found = False

# for p in pins:
#     if p == pin:
#         print("PIN correct")
#         found = True
#         break

# if not found:
#     print("Wrong PIN")


##   ---6---
# """   EMPLOYEES RECORD (DICTIONARY INSIDE LIST)   """
# employees = [
#     {"id": 101, "name": "Aman"},
#     {"id": 102, "name": "Ravi"}
# ]

# emp_id = 105
# found = False

# for e in employees:
#     if e["id"] == emp_id:
#         print("Employee:", e["name"])
#         found = True
#         break

# if not found:
#     print("Employee not found")


##   ---7---
# """   LOGIN SYSTEM (USER NAME + PASSWORD)   """
# users = [
#     {"user": "admin", "pass": "123"},
#     {"user": "guest", "pass": "000"}
# ]

# u = "admin"
# p = "123"
# found = False

# for i in users:
#     if i["user"] == u and i["pass"] == p:
#         print("Login successful")
#         found = True
#         break

# if not found:
#     print("Login failed")


##   ---8---
# """   BUS TICKET SEAT CHECK   """
# seats = [1, 2, 3, 4, 5]
# seat_no = 6
# found = False

# for s in seats:
#     if s == seat_no:
#         print("Seat booked")
#         found = True
#         break

# if not found:
#     print("Seat not available")


##   ---9---
# """   ONLINE EXAM ROLL NUMBER   """
# rolls = [101, 102, 103]
# roll = 104
# found = False

# for r in rolls:
#     if r == roll:
#         print("Eligible for exam")
#         found = True
#         break

# if not found:
#     print("Not registered")


##   ---10---
# """   BANK ACCOUNT VARIFICATION   """
# accounts = [
#     {"acc": 111, "name": "Raj"},
#     {"acc": 222, "name": "Neha"}
# ]

# acc_no = 222
# found = False

# for a in accounts:
#     if a["acc"] == acc_no:
#         print("Account holder:", a["name"])
#         found = True
#         break

# if not found:
#     print("Invalid account number")








