from functools import reduce
"""
try:
    with open("hello.txt","r") as f:
        print(f.read())
except Exception as e:
    print(e)
    print("bye")

def div(n):
    if n%5==0:
        return True
    else:
        return False

x=list(filter(div,l))
print(x)
"""

def greater(a,b):
    if a>b:
        return a
    else:
        return b
l=[1,2,3,4,5,10]
x=reduce(greater,l)
print(x)