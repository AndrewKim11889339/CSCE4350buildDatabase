#ak2555 Andrew Kim
from index import Index

#testing what we have
index = Index()

name1 = input("Enter name: ")
index.set("name", name1)
print(index.get("name"))  

while True:
    try:
        age1 = int(input("Enter age:"))
        index.set("age", age1)
        print(index.get("age")) 
        break
    except TypeError:
        print("not int")
        continue

name2 = input("Enter name: ")
index.set("name", name2)
print(index.get("name"))  

print(index.data)