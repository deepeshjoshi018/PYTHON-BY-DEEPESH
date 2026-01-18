'''
  s = "Hello"
print(s)


a = "Hello"
b = 'World'
c = """Python"""


name = input("Enter your name: ")
print(name)
print(type(name))


s = "Python"

print(s[0])   # P
print(s[1])   # y
print(s[-1])  # n


s = "Python"

print(s[0:4])   # Pyth
print(s[2:])    # thon
print(s[:3])    # Pyt
print(s[::-1])  # nohtyP (reverse)



s = "Hello"
print(len(s))   # 5

'''


''' 
# main funactions of string in python  

strr = "deepesh joshi"

print(strr.upper()) # DEEPESH JOSHI
print(strr.lower()) # deepesh joshi
print(strr.capitalize()) # Deepesh joshi
print(strr.title()) # Deepesh Joshi
print(strr.count('e')) 
print(strr.find('j'))
print(strr.strip()) # deepesh joshi extra space remove  
print(strr.replace("deepesh", "deepeak"))
print(strr.split(" "))
print(strr.index('j'))



'''
''' 

# string cheak funactions in python 

love = "i love harsita"

print(love.isalpha())  # cheak all charcter are alphabetic 
print(love.isdigit()) # cheak all charcter are dights
print(love.isalnum()) # cheak all charcter are alpabetic and digits 
print(love.startswith("i")) # cheak string start with given charcter 
print(love.endswith("a")) # cheak string end with given charcter 



''' 


'''
# 2 strings concatination in python programing 


a1 ="deepesh"
a2 ="harsita"

c = a1 + " " + a2
print(c)


'''
''' 

# string formating in python programing 

strr ="deepesh"
love ="harsita"

 # print("my name is ",strr,"my love is ",love)
 
print(f"my name is {strr} my love is {love}")

'''




'''

#mutipal string input in python programing 

a,b=input("enter two string :").split()

print("first string is :",a)
print("secound string is :",b)


'''
'''

# string printing with the help of loop in python programing 


strr = "deepesh joshi"
for i in strr :
    print(i)
    
    '''
    
    
  
    
    #string reversing in python programing 
   
   # step 1 : this is simple method to reverse string in python  
 #  strr = "harsita mishra"
 
 # print(strr[::-1])


'''
# step : this is another method to reverse string in python 


a = "deepesh"
rev=""

for i in a:
 rev =i+rev

print(rev)

'''




''' 
# string to list and list to string 

strrr="deepesh joshi python"

print(strrr.split()) # change string using split() funacton in list fome 


liii =["deepesh","joshi","it","cs"]

strrrr="".join(liii) # WITH THE HELP OF JOIN METHOD CHANGE LIST TO STRING FOME 

print(strrrr) 


'''

# a simple program to cheak stroge password in python 


a = input("enter youar password ...")

if len(a)>=8 :  
  print("this is strong password ")
  
else :
  print("pleash try new password  this is weak password ")
  print(type(a))
  
  