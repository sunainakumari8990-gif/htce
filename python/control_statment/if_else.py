#           ---- 1 ----
number=int(input("enter any number: "))
if number % 2 == 0:
    print("even number")
else:
    print("odd number")


#          ---- 2 ----
hindi=int(input("enter hindi marks: "))
math=int(input("enter math marks: "))
science=int(input("enter science marks: "))
english=int(input("enter english marks: "))
computer=int(input("enter computer marks: "))

total_marks = hindi + math + science + english + computer
print("total marks= ",total_marks)
percentage = total_marks/5
print("percentage= ",percentage)

if percentage>=80:
    print("Grade 'A'")
elif percentage>=60:
    print("Grade 'B'")
elif percentage>=40:
    print("Grade 'B'")
else:
    print("FAIL!")


#           ---- 3 ----
id=input("enter id: ")
if id.isdigit() and len(id)==10:
    print("You are right.")
else:
    print("You are not right!")



#           ---- 4 ----
password=input("create a password: ")
if password.isalnum() and 8<= len(password) <=15:
    print("valid password ")
else:
    print("invalid password!")
    print("allow only charactors and digits between 8 to 15.")



#           ---- 5 ----
age=int(input("please enter your age: "))
if age >=18:
    print("You are eligible for vote.")
else:
    print("Your are not eligible for vote!")


#          ---- 6 ----
seved_username="sunaina"
user_input=input("please enter user name: ")
if seved_username==user_input.lower():
    print("Login Successful!")
else:
    print("Invalid user name!")


#          ---- 7 ----
email=input("please Your Email: ")
if email.endswith("@gmail.com"):
    print("valid email!")
else:
    print("INVALID EMAIL!")


#          ---- 8 ----
text="python is a very easy language"
if "python" in text.lower():
    print("keyword found!")
else:
    print("keyword not found!")



#          ---- 9 ----
signal = input("enter color(red or green or yellow): ")
if signal == "green":
    print("Go")
elif signal == "yellow":
    print("Wait")
else:
   print("Stop")



#          ---- 10 ----
battery =int(input("Enter phone's battery percentage: "))
if battery >= 60:
    print("Best performace.")
elif battery>=40:
    print("Batter performsnce.")
elif battery>=20:
    print("battery batter.")
else:
    print("Low battery!")


#         ---- 11 ----
hindi=int(input("enter hindi marks: "))
math=int(input("enter math marks: "))
science=int(input("enter science marks: "))
english=int(input("enter english marks: "))
computer=int(input("enter computer marks: "))

total_marks = hindi + math + science + english + computer
print("total marks= ",total_marks)
percentage = total_marks/5
print("percentage= ",percentage)
if percentage>=60:
    print("pass->1st division")
else:
    print("fail")



#          ---- 12 ----
saved_name="sunaina kumari"
user_input=input("Enter user name: ")
if saved_name==user_input.lower():
    print("Login successful!")
    print("Congratulation")
else:
    print("Invalid name!")



#          ---- 13 ----
hindi=int(input("enter your hindi_marks: "))
maths=int(input("enter your math_marks: "))
english=int(input("enter your english_marks:  "))
computer=int(input("enter your computer_marks:"))

total_marks = hindi + maths +english + computer
print("total_marks= ",total_marks)
percentage = total_marks/4
print("percentage= ",percentage)

if percentage>=60:
    print("1st division")
elif percentage>=45:
    print("2nd division")
elif percentage>=33:
    print("3rd division")
else:
    print("fail")