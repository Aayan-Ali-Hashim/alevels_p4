# write a program that asks user to enter their fullname and store the name in variable
#  called FullName and then displays the name in
#  uppercase then in lowercase then display the total number of charater in the name
name = input( "enter your name")
FullName = name 
FullNameUpper = FullName.upper()
print(FullName) 
FullNameLower = FullName.lower()
print(FullNameLower)
for i in range(0,len(FullName)):
    i = i + 1
    print(i)


