
grades = [78, 92, 85, 63, 88]
grades.insert(1,90)
grades.sort()
print(sorted(grades, reverse = True))
grades.reverse()
print(grades)




students = {
    "g": 85,
    "gg": 92,
    "gg": 78
}

print(students.get("g"))
print(students.get("ff", "Error"))