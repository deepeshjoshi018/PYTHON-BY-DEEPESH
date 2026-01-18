'''

sett= {
    1,2,45,6
}

print(type(sett))


# tuple or list ko set me convert karna 

a =(3,4,5,6,6,2,5,6)

b = set(a)

print(type(b))


a={3,4,5,6,7,8,9}
a.add(233)
print(a) # set hamasa unorder hota he  or duplicat value nhi leta he  or yer unindexed hote he 



k={4,54,544,24,34,43}
k.remove(4)
k.pop() # set me pop karne pr random value remove hota he
k.clear() # set ko emty karne ke liye use hota he

'''

a ={1,2,3,4,5,6,7}
b ={1,9,10,11,12}

print(a.union(b)) # combine both set
print(a.intersection(b)) # common element dono set me se  1 comman element he 
print(a.difference(b)) # jo element a me he or b me nhi he vo show karega
print(b.difference(a)) # jo element b me he or a me nhi he vo show karega
print(a.symmetric_difference(b)) # jo element dono me se ek me he vo show karega