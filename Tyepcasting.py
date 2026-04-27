from typing import Type


name = 'Penguin' 
age = 11
is_student = True
weight = 10000.00000000000000000
print('Name :',name)
print('Data Type Of Name is',type(name))
print('Age :',age)
print('Data Type Of Age is',type(age))
print('is_student :',is_student)
print('Data Type Of Student is',type(is_student))
print('Weight :',weight)
print("Data Type Of Weight is",type(weight)) 
print('\n After Type Casting....')
age = str(age)
print(age)
print("Data Type of age is",type(age))
weight =int(weight)
print(weight)
print('Data Type of Weight is',type(weight))