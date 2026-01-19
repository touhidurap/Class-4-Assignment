students = {
    "Rahim": 83,
    "Karim": 95,
    "Shafiq": 90
}
max_key = max(students, key=students.get)
print("Name of the student who got the highest marks:", max_key)