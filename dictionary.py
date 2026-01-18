'''

love= []

l1 = input("enter youar love name :")
love.append(l1)
l2=input("enter youar love sarname ")
love.append(l2)
l3=input("enter youar love dob : ")
love.append(l3)

print(love)

print(len(love[0]))
print(len(love[1]))
print(len(love[2]))

print(sum(love))


 '''

a = {
    
    "name":"deepesh",
    "branch":"information tecnologye",
    "age": 19,
    "love ":"harsita "
    
    
}
'''

print(a["name"])
print(a.items())
print(a.keys())
print(a.values())

a.update({
    "name": "deepesh joshi ",
    "new":"new add using update funaction"
})
print(a["name"])
print(a)


 


v = {
    "name":"deepesh",
    "branch":"informationtecnology",
    "age":19,
    "li":[3,3]
    
    
    
}
print(v)

print(v.get("name"))


data = {
    "name": "Deepesh",
    "age": 20,
    "city": "Delhi"
}

removed = data.pop("age")

print("Removed value:", removed)
print("Dictionary now:", data)





all clear karne ke liye emty banae ke liye use hota he 

data = {
    "name": "Deepesh",
    "age": 20,
    "city": "Delhi"
}
data.clear()
print(data)

'''

a = {
    "name":"deepesh",
    "branch":"informationtecnology",
    "age":19,
    "li":[3,3]
}

a2 =a.copy()
print(a2)
print(a2.get("nam"))