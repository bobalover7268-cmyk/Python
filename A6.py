name = "potato"
age = 17
is_student = True
weight = 110.7

print("name = ", name)
print("age = ", age)
print("is_student = ", is_student)
print("weight = ", weight)

print("data type of name:", type(name))
print("data type of age:", type(age))
print("data type of is_student:", type(is_student))
print("data type of weight:", type(weight))

print("after type casting")
age = str(age)
print("data type of age:", type(age))
print("age = ", age)

weight = int(weight)
print("data type of weight:", type(weight))
print("weight = ", weight)
