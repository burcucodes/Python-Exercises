students={}
#Ask the user for at least 3 students
while len(students)<3: 
    name=input(f"Student{len(students)+1} name:")
    grades=[]
#Each student gets 3 grades
    for i in range(3):
     grade=float(input(f"{i+1} grade for {name}:"))
     grades.append(grade)
     students[name]=grades

print(students)


# Each student's average

for name, grades in students.items():
    average = sum(grades) / len(grades)
    print(f"{name}'s average: {average}")



# Show the student with the highest average
# The student name will be the key, and the average will be the value.
average = {}

for name, grades in students.items():
    average[name] = sum(grades) / len(grades)

highest_average = max(average, key=average.get)

print("Best student:", highest_average)
print("Highest average:", average[highest_average])
