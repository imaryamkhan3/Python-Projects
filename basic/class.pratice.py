"""
class Programmer:
     company="microsoft"
     def __init__(self,name,age):
          self.name=name
          self.age=age

p=Programmer("maryam",12)
print(p.name,p.age)

class calculator:
    def __init__(self,n):
         self.n=n
    def square(self):
         print(self.n*self.n)

p=calculator(4)
p.square()

class employyee:
    salary=10
    @property
    def salaryafterinc(self):
        self.salary=self.salary+2
        return self.salary
e=employyee()
print(e.salaryafterinc)
"""