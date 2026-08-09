d={}
name=input("Enter name ")
d.update({"Name":name})
prof=input("Enter profession ")
d.update({"Profession":prof})
city=input("Enter city ")
d.update({"City":city})

hobbies=input("Enter hobbies (comma sseperated ) ")

job=input("Enter job ")
d.update({"Job":job})
hobbies.split(",")

hob1 = hobbies[0].strip()
hob2 = hobbies[1].strip()
hob3 = hobbies[2].strip()
hob4 = hobbies[3].strip()
s={hob1,hob2,hob3,hob4}

print("\t PROFILE \n\n Name : ",d["Name"],
"\n Profession : ",d["Profession"],
"\n City : ",d["City"],
"\n Job : ",d["Job"],
"\n Hobbies : ",s)