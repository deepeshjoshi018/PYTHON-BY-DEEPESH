
''' 
a=(3,4,43,5,5,3,3,2,2)

for i in a :
    
    print(i)
    
    
    
    '''
    
a = (3,4,43,5,5,3,3,2,2)
rev = ()

for i in a:
    rev = (i,) + rev

print(rev)
