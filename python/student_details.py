#      --- type-1 ---
student=[
#student 1
{
"id":int(input("please ener student's id: ")),
"name":input("please enter student's name: "),
"address":input("please enter student's address: "),
"email":input("please enter student's email: "),
"collage_name":input("please enter student's collage name: "),
"course_name":input("please enter student's course name: "),
"collage_fee":int(input("please enter student's collage fee: "))
},
#student 2
{
"id":int(input("please ener student's id: ")),
"name":input("please enter student's name: "),
"address":input("please enter student's address: "),
"email":input("please enter student's email: "),
"collage_name":input("please enter student's collage name: "),
"course_name":input("please enter student's course name: "),
"collage_fee":int(input("please enter student's collage fee: "))
},
#student 3
{
"id":int(input("please ener student's id: ")),
"name":input("please enter student's name: "),
"address":input("please enter student's address: "),
"email":input("please enter student's email: "),
"collage_name":input("please enter student's collage name: "),
"course_name":input("please enter student's course name: "),
"collage_fee":int(input("please enter student's collage fee: "))
},
#student 4
{
"id":int(input("please ener student's id: ")),
"name":input("please enter student's name: "),
"address":input("please enter student's address: "),
"email":input("please enter student's email: "),
"collage_name":input("please enter student's collage name: "),
"course_name":input("please enter student's course name: "),
"collage_fee":int(input("please enter student's collage fee: "))
},
#atudent 5
{
"id":int(input("please ener student's id: ")),
"name":input("please enter student's name: "),
"address":input("please enter student's address: "),
"email":input("please enter student's email: "),
"collage_name":input("please enter student's collage name: "),
"course_name":input("please enter student's course name: "),
"collage_fee":int(input("please enter student's collage fee: "))
}
]

entered_id=int(input("enter student's id: "))

if students[0]["id"]==entered_id:
    print(f"-----id= {students[0]['id']}-----")
    print(f"name= {students[0]['name']}")
    print(f"address= {students[0]['address']}")
    print(f"email= {students[0]['email']}")
    print(f"collage name= {students[0]['collage_name']}")
    print(f"course name= {students[0]['course_name']}")
    print(f"collage fee= {students[0]['collage_fee']}")

elif students[1]["id"]==entered_id:
    print(f"-----id= {students[1]['id']}-----")
    print(f"name= {students[1]['name']}")
    print(f"address= {students[1]['address']}")
    print(f"email= {students[1]['email']}")
    print(f"collage name= {students[1]['collage_name']}")
    print(f"course name= {students[1]['course_name']}")
    print(f"collage fee= {students[1]['collage_fee']}")

elif students[2]["id"]==entered_id:
    print(f"-----id= {students[2]['id']}-----")
    print(f"name= {students[2]['name']}")
    print(f"address= {students[2]['address']}")
    print(f"email= {students[2]['email']}")
    print(f"collage name= {students[2]['collage_name']}")
    print(f"course name= {students[2]['course_name']}")
    print(f"collage fee= {students[2]['collage_fee']}")

elif students[3]["id"]==entered_id:
    print(f"-----id= {students[3]['id']}-----")
    print(f"name= {students[3]['name']}")
    print(f"address= {students[3]['address']}")
    print(f"email= {students[3]['email']}")
    print(f"collage name= {students[3]['collage_name']}")
    print(f"course name= {students[3]['course_name']}")
    print(f"collage fee= {students[3]['collage_fee']}")

elif students[4]["id"]==entered_id:
    print(f"-----id= {students[4]['id']}-----")
    print(f"name= {students[4]['name']}")
    print(f"address= {students[4]['address']}")
    print(f"email= {students[4]['email']}")
    print(f"collage name= {students[4]['collage_name']}")
    print(f"course name= {students[4]['course_name']}")
    print(f"collage fee= {students[4]['collage_fee']}")

else:
    print("IN VALID ID!")



#      --- type-2 ---
students=[
#student_1=
{
"id":101,
"name":"Sunaina kumari",
"address":"Mirganj",
"email":"sunaina@gmail.com",
"collage_name":"DDU Univercity(Gorakhpur)",
"collage_fee":30000,
"course_name":"BBA"
},
#student_2=
{
"id":102,
"name":"Prem kumar",
"address":"Hathuaa",
"email":"prem@gmail.com",
"collage_name":"Gopeswar collage(Hathuaa)",
"collage_fee":40000,
"course_name":"BSC"
},

#student_3=
{
"id":103,
"name":"Ravi kumar",
"address":"Hakhauli",
"email":"ravi@gmail.com",
"collage_name":"Kamlaray collage(Gopalganj)",
"collage_fee":50000,
"course_name":"BCA"
},
#student_4=
{
"id":104,
"name":"Rahul kumar",
"address":"Hathuaa",
"email":"rahul@gmail.com",
"collage_name":"Jaiprakash Univercity(chhapra)",
"collage_fee":70000,
"course_name":"BSC"
},
#student_5=
{
"id":105,
"name":"Kajal kumari",
"address":"pipra khas",
"email":"kajal@gmail.com",
"collage_name":"Sahu jain mahila collage(Mirgamj)",
"collage_fee":35000,
"course_name":"BSC"
}
]

entered_id=int(input("enter student's id: "))

if students[0]["id"]==entered_id:
    print(f"-----id= {students[0]['id']}-----")
    print(f"name= {students[0]['name']}")
    print(f"address= {students[0]['address']}")
    print(f"email= {students[0]['email']}")
    print(f"collage name= {students[0]['collage_name']}")
    print(f"course name= {students[0]['course_name']}")
    print(f"collage fee= {students[0]['collage_fee']}")

elif students[1]["id"]==entered_id:
    print(f"-----id= {students[1]['id']}-----")
    print(f"name= {students[1]['name']}")
    print(f"address= {students[1]['address']}")
    print(f"email= {students[1]['email']}")
    print(f"collage name= {students[1]['collage_name']}")
    print(f"course name= {students[1]['course_name']}")
    print(f"collage fee= {students[1]['collage_fee']}")

elif students[2]["id"]==entered_id:
    print(f"-----id= {students[2]['id']}-----")
    print(f"name= {students[2]['name']}")
    print(f"address= {students[2]['address']}")
    print(f"email= {students[2]['email']}")
    print(f"collage name= {students[2]['collage_name']}")
    print(f"course name= {students[2]['course_name']}")
    print(f"collage fee= {students[2]['collage_fee']}")

elif students[3]["id"]==entered_id:
    print(f"-----id= {students[3]['id']}-----")
    print(f"name= {students[3]['name']}")
    print(f"address= {students[3]['address']}")
    print(f"email= {students[3]['email']}")
    print(f"collage name= {students[3]['collage_name']}")
    print(f"course name= {students[3]['course_name']}")
    print(f"collage fee= {students[3]['collage_fee']}")

elif students[4]["id"]==entered_id:
    print(f"-----id= {students[4]['id']}-----")
    print(f"name= {students[4]['name']}")
    print(f"address= {students[4]['address']}")
    print(f"email= {students[4]['email']}")
    print(f"collage name= {students[4]['collage_name']}")
    print(f"course name= {students[4]['course_name']}")
    print(f"collage fee= {students[4]['collage_fee']}")

else:
    print("IN VALID ID!")



#   --- type-3 by validation ---
students=[
#-----student_1-----
{
"id":int(input("please ener student's id: ")),
"name":input("please enter student's name: "),
"address":input("please enter student's address: "),
"email":input("please enter student's email: "),
"collage_name":input("please enter student's collage name: "),
"course_name":input("please enter student's course name: "),
"collage_fee":int(input("please enter student's collage fee: "))
},
{
#-----student_2-----
"id":int(input("please ener student's id: ")),
"name":input("please enter student's name: "),
"address":input("please enter student's address: "),
"email":input("please enter student's email: "),
"collage_name":input("please enter student's collage name: "),
"course_name":input("please enter student's course name: "),
"collage_fee":int(input("please enter student's collage fee: "))
},
{
#-----student_3-----
"id":int(input("please ener student's id: ")),
"name":input("please enter student's name: "),
"address":input("please enter student's address: "),
"email":input("please enter student's email: "),
"collage_name":input("please enter student's collage name: "),
"course_name":input("please enter student's course name: "),
"collage_fee":int(input("please enter student's collage fee: "))
},
{
#-----student_4-----
"id":int(input("please ener student's id: ")),
"name":input("please enter student's name: "),
"address":input("please enter student's address: "),
"email":input("please enter student's email: "),
"collage_name":input("please enter student's collage name: "),
"course_name":input("please enter student's course name: "),
"collage_fee":int(input("please enter student's collage fee: "))
},
{
#-----student_5-----
"id":int(input("please ener student's id: ")),
"name":input("please enter student's name: "),
"address":input("please enter student's address: "),
"email":input("please enter student's email: "),
"collage_name":input("please enter student's collage name: "),
"course_name":input("please enter student's course name: "),
"collage_fee":int(input("please enter student's collage fee: "))
}
]

user_enter_id=int (input("please enter your id: "))

if students[0]["id"]==user_enter_id:
    print(f"-----id= {students[0]['id']}-----")
    if students[0]["name"].replace(" ","").isalpha():
        print(f"name= {students[0]['name']}")
        if len(students[0]["address"])>3 and students[0]["address"].replace(" ","").isalnum():
            print(f"address= {students[0]['address']}")
            if students[0]["email"].endswith("@gmail.com"):
                print(f"email= {students[0]['email']}")
                if students[0]["collage_name"].replace(" ","").isalpha():
                    print(f"collage name= {students[0]['collage_name']}")
                    if students[0]["course_name"].replace(" ","").isalpha():
                        print(f"course name= {students[0]['course_name']}")
                        if students[0]['collage_fee'] >0:
                            print(f"collage fee= {students[0]['collage_fee']}")


elif students[1]["id"]==user_enter_id:
    print(f"-----id= {students[1]['id']}-----")
    if students[1]["name"].replace(" ","").isalpha():
        print(f"name= {students[1]['name']}")
        if len(students[1]["address"])>3 and students[1]["address"].replace(" ","").isalnum():
            print(f"address= {students[1]['address']}")
            if students[1]["email"].endswith("@gmail.com"):
                print(f"email= {students[1]['email']}")
                if students[1]["collage_name"].replace(" ","").isalpha():
                    print(f"collage name= {students[1]['collage_name']}")
                    if students[1]["course_name"].replace(" ","").isalpha():
                        print(f"course name= {students[1]['course_name']}")
                        if students[1]['collage_fee'] >0:
                            print(f"collage fee= {students[1]['collage_fee']}")


elif students[2]["id"]==user_enter_id:
    print(f"-----id= {students[2]['id']}-----")
    if students[2]["name"].replace(" ","").isalpha():
        print(f"name= {students[2]['name']}")
        if len(students[2]["address"])>3 and students[2]["address"].replace(" ","").isalnum():
            print(f"address= {students[2]['address']}")
            if students[2]["email"].endswith("@gmail.com"):
                print(f"email= {students[2]['email']}")
                if students[2]["collage_name"].replace(" ","").isalpha():
                    print(f"collage name= {students[2]['collage_name']}")
                    if students[2]["course_name"].replace(" ","").isalpha():
                        print(f"course name= {students[2]['course_name']}")
                        if students[2]['collage_fee'] >0:
                            print(f"collage fee= {students[2]['collage_fee']}")
                        

elif students[3]["id"]==user_enter_id:
    print(f"-----id= {students[3]['id']}-----")
    if students[3]["name"].replace(" ","").isalpha():
        print(f"name= {students[3]['name']}")
        if len(students[3]["address"])>3 and students[3]["address"].replace(" ","").isalnum():
            print(f"address= {students[3]['address']}")
            if students[3]["email"].endswith("@gmail.com"):
                print(f"email= {students[3]['email']}")
                if students[3]["collage_name"].replace(" ","").isalpha():
                    print(f"collage name= {students[3]['collage_name']}")
                    if students[3]["course_name"].replace(" ","").isalpha():
                        print(f"course name= {students[3]['course_name']}")
                        if students[3]['collage_fee'] >0:
                            print(f"collage fee= {students[3]['collage_fee']}")
                        

elif students[4]["id"]==user_enter_id:
    print(f"-----id= {students[4]['id']}-----")
    if students[4]["name"].replace(" ","").isalpha():
        print(f"name= {students[4]['name']}")
        if len(students[4]["address"])>3 and students[4]["address"].replace(" ","").isalnum():
            print(f"address= {students[4]['address']}")
            if students[4]["email"].endswith("@gmail.com"):
                print(f"email= {students[4]['email']}")
                if students[4]["collage_name"].replace(" ","").isalpha():
                    print(f"collage name= {students[4]['collage_name']}")
                    if students[4]["course_name"].replace(" ","").isalpha():
                        print(f"course name= {students[4]['course_name']}")
                        if students[4]['collage_fee'] >0:
                            print(f"collage fee= {students[4]['collage_fee']}")


else:
    print("Invalid id!")

