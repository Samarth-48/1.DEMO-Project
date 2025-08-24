

name= input("Enter Your Name:")

if name=="":
    print("You did not Enterd your Name")
else:
    print(f"Hello {name}")

    age= input("Enter Your Age:")    

    if age=="":
        print("You did not Enterd Your age")
    else:    
        
        print(f"You are {age} Year's old") 




name = input("Enter Your Name:")

if name=="":
    print("You did not Enter Your Name:(")
else:
    print(f"Your Name is {name}:)")
    age = input("Enter Your Age:")

    if age=="":
        print("You did not Enter your age:(")
        
    else:
        print(f"You are {age} Year's Old:)")


name= input("Enter Your Name:")

while name=="":
    print("You did not Enter your name")
    name= input("Enter Your Name:")
print(f"Hello {name}")







for i in range (1,6):
    if i==3:
        break
    print(i)


for i in range(0,11):
    if i%2 !=0:
        continue
    print(i)









