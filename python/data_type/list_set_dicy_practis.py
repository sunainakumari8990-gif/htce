# """   1   """
# #list ke ander tuple + set + dictionary
# data=[
# ("ram", 20),                    #tuple
# {"math", "science","english"},  #set
# {"city":"Delhi","pin":110001}   #dictionary
# ]
# print(f"{data[0][0]}\n,{data[0][1]}")
# print(f"{data[1]}\n")
# print(f"{data[2]["city"]}\n,{data[2]["pin"]}")


# """   2   """
# #Dictionry ke ander List + Tuple + Set
# Student={
#     "name":"sita",
#     "marks":[80,75,90],
#     "dob":(12,5,2003),
#     "subjects":{"Math","CS"}
# }
# print(Student)


# """   3   """
# #List of Dictionaries (Most Important*)
# students = [
#     {"id": 1, "name": "Aman"},
#     {"id": 2, "name": "Riya"},
#     {"id": 3, "name": "Neha"}
# ]
# print(students[1]["name"])


# """   4   """
# #Tuple ke ander List + Dictionary
# info=(
# [1,2,3],
# {"course":"python"}
# )
# print(info)


# """   5   """
# #Set ke ander Tuple (Allowed)
# data_set={
#     (1,2),
#     (3,4)
# }
# print(data_set)
# """NOTE:
# -->Set ke ander list not allowes
# -->Set ke ander dictionary not allowed
# -->Set ke ander tuple allowed"""


# """   6   """
# student = {
#     "name": "Sunaina",
#     "skills": ["Python", "C"],          # list
#     "projects": ("AI", "Web"),          # tuple
#     "languages": {"Hindi", "English"}   # set
# }
# print(student["skills"][0])


# """SHORT REVISION TABLE
# DATA TYPE       ORDERED     MUTABLE     DUPLICATE
# LIST            yes         yes         yes
# TUPLE           yes         not         yes
# SET             not         yes         not
# DICTIONARY      yes         yes         not(key)"""


# #---- AMAZON/E-COMMERCE(1-10) ----

# """   Amazon User Cart   """
# cart = {
#     "user": "Sunaina",
#     "items": ["Mobile", "Laptop"],
#     "payment": ("UPI", "Success"),
#     "pincode": {800001}
# }
# print(cart)


# """   Amazon Product Details   """
# product = {
#     "name": "Laptop",
#     "price": 55000,
#     "colors": {"Black", "Silver"},
#     "ratings": (4.5, 4.6)
# }
# print(product["colors"])


# """   Amazon Oeder List   """
# orders = [
#     {"id": 101, "item": "Shoes"},
#     {"id": 102, "item": "Watch"}
# ]
# print(orders[0]["item"])


# """   Amazon Delivery System   """
# delivery = {
#     "address": "Delhi",
#     "slots": ("Morning", "Evening"),
#     "days": ["Mon", "Tue"],
#     "service": {"Prime"}
# }
# print(delivery["slots"])


# """   Amazon Prime User   """
# prime = {
#     "user": "Aman",
#     "benefits": ["Free Delivery", "Movies"],
#     "validity": (2024, 2026)
# }
# print(prime["benefits"])


# """   YouTube Channel   """
# channel = {
#     "name": "TechWorld",
#     "videos": 120,
#     "categories": {"Tech", "Education"},
#     "started": (2020,)
# }
# print(channel)


# """   YouTube Video Info   """
# video = {
#     "title": "Python Basics",
#     "likes": 1200,
#     "comments": ["Nice", "Helpful"],
#     "quality": ("720p", "1080p")
# }
# print(video["comments"])


# """   YouTube Playlist   """
# playlist = {
#     "name": "Python Course",
#     "videos": ["Intro", "Loops", "Functions"]
# }
# print(playlist["videos"][1])


# """   YouTube Subscriber Data   """
# subs = {
#     "count": 50000,
#     "countries": {"India", "USA"}
# }
# print(subs)


# """   YouTube Watch History   """
# history = [
#     ("Python", 10),
#     ("C Language", 15)
# ]
# print(history)


# #---INSTAGRAM / SOCIAL MEDIA---

# """   Instagram Profile   """
# profile = {
#     "username": "sunaina_01",
#     "followers": 500,
#     "posts": ["Pic1", "Pic2"],
#     "verified": (False,)
# }
# print(profile)


# """   Instagram Story   """
# story = {
#     "views": 120,
#     "emojis": {"❤️", "🔥"}
# }
# print(story["emojis"])


# """   Instagram Messages   """
# chat = [
#     {"from": "Aman", "msg": "Hi"},
#     {"from": "Sunaina", "msg": "Hello"}
# ]
# print(chat[1]["msg"])


# """   Instagram Reels   """
# reel = {
#     "music": "Trending",
#     "likes": 2000,
#     "tags": {"fun", "dance"}
# }
# print(reel)


# """   Instagram Bio   """
# bio = ("Coder", "Student", "Creator")
# print(bio)


# # ---COLLEGE / STUDENT SYSTEM---

# """   Student Record   """
# student = {
#     "name": "Sunaina",
#     "subjects": ["Python", "C"],
#     "roll": (101,),
#     "clubs": {"Coding", "Music"}
# }
# print(student)


# """   Exam Marks   """
# marks = {
#     "theory": [80, 75],
#     "practical": (90,)
# }
# print(marks)


# """   Library System   """
# library = {
#     "books": {"Python", "C"},
#     "issued": ["Python"]
# }
# print(library)


# """   Hostel Room   """
# room = {
#     "room_no": 12,
#     "students": ("Aman", "Sunaina")
# }
# print(room)


# """   Placement Data   """
# placement = {
#     "company": "TCS",
#     "package": 3.5,
#     "skills": {"Python", "SQL"}
# }
# print(placement)

# """NOTE:
# Har data type ka apna kaam hota hai
# Data Type       	Kyun use karte hain
# List            	Order + changeable data
# Tuple           	Fixed / secure data
# Set             	Duplicate hatane ke liye
# Dictionary      	Real life record (key-value)"""


