# Task 1 : Create a contact Book :
'''contacts = {"Ahmed":"01026846976","Dina":"01246835650","Hatem":"01553749739"}
updated_contacts = {"Sohila":"01234567890","Adham":"01003245673","Adam":"01167829450"}
contacts.update(updated_contacts)
print(contacts)
specific_contact = input("Please enter the name that you search for it ")
print("Here is his or her phone number ")
print(contacts.get(specific_contact))'''


# Task 2 : Student Grades :
students = [
    {"name": "Ali", "grades": [85, 90, 78]},
    {"name": "Sara", "grades": [92, 88, 95]},
    {"name": "Omar", "grades": [70, 75, 80]}
]

for student in students:
    average = sum(student["grades"]) / len(student["grades"])
    print(student["name"], "average grade is:", average)