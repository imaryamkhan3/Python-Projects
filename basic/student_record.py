no=int(input("Enter number of students u want to enter "))
i=1
f=open("studentlist.txt","w")
while i<=no :
    name=input("Enter name ")
    marks=input("Enter marks ")
    f.write(name)
    f.write(":")
    f.write(marks)
    f.write("\n")
    i+=1
f.close()