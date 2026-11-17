# Exercise 2

student = {
    "name": "fatmanur",
    "department": "Computer Engineering",
    "grades": {
        "python": [70, 85, 95],
        "mathematics": [60, 80, 100]
    },
    "skills": ["Python", "Git", "Python", "VS Code", "Git"],
    "active": True
}

course_info = ("Python", "Beginner", "Python", 2026)
student["name"] = student["name"][0].upper() + student["name"][1:]
print(student["name"])
print(student["grades"]["python"][-1])
student["grades"]["mathematics"][1] = 90
print(student["grades"]["mathematics"][1])
python_average = sum(student["grades"]["python"])/len(student["grades"]["python"])
student["python_average"] = python_average
print(python_average)
print(set(student["skills"]))
print(len(set(student["skills"])))
student["city"] = "Konya"
print(student)
print(student["active"])
print(type(student["active"]))
print(course_info.count("Python"))
print(course_info.index("Beginner"))
