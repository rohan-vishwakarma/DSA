from collections import namedtuple
# 1. list is a inbuild data structure and ordered collection of elements which iss mutable and allow duplicate values
elements = [12, 23, 45, 55, 67, 78]

elements.append(12)
elements.index(12)

print("list: ",elements)

# 2. tuple is a inbuilt data structure of python and ordered collection of elements which allow duplicate values and mutable

elements = (12, 13, 14, 15, 16)
numbers = namedtuple("numbers", ["twelve", "thirteen", "fourteen", "fifteen", "sixteen"])
print("tuple: ",numbers(*elements).twelve)


#3 Set is a unordered collection of an elements which is mutable and does not allow duplicate values

students = {"rohan", "amit", "raj"}
students.add("raj")
print(students)