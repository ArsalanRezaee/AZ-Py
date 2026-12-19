student = {
     'name' : 'arsi', 'age' : 20, 'grade' : 17
     }

student['name'] = 'reza'
student['age'] = 25

student.update({'avg':20})

del student['age']

student['study']="computer"

print(student)

print(student.keys())

print(student.values())

print("******")

for keys in student.keys():
    print(keys)

print("******")

for value in student.values():
    print(value)

print("******")
 
