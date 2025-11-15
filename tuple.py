'''y=(5,5.5,"5",5)
for i in range(len(y)):
	print(i)
	print(y[i])
	print()
print("=================================")
for j in y:
	print(j)'''

'''#Product of tuble item
x=(5,4,3,2,1)
y=1
for i in x:
	y*=i
print(y)'''

#create nested tuple
'''print("std : name , marks ,age")
std=(
	("rajvi","55","18"),
	("mina","44","19"))
print(std)
print(std[0][1])'''


#Create a tuple of tuples
students = (
    ("Harsh", 20, "B.Tech"),
    ("Riya", 19, "B.Sc"),
    ("Aman", 21, "BCA"),
    ("rajvi",18,"BCOM"),
    ("siya",19,"BBA")
)

# Print the entire tuple
print("Tuple of Tuples:")
print(students)

# Access the first tuple
print("\nFirst student's details:", students[0])

# Access specific elements
print("all students course")
print("course of first student:", students[0][2])
print("course of second student:", students[1][2])
print("Course of third student:",students[2][2])
print("Course of Forth student:",students[3][2])
print("Course of fifth student:",students[4][2])