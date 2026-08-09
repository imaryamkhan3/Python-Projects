no=int(input("Enter number of entries u want to do "))
i=1
f=open("diary.txt","w")
while i<=no :
    entry=input("Enter ")
    f.write(entry)
    f.write("\n")
    i+=1
f.close()
f=open("diary.txt","r")
x=input("Enter word to search the line ")
for line in f:
    if x in line:
     print(line)
f.close()

