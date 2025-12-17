#Challenge1
nb=int(input("Enter a number: "))
length=int(input("Enter a length: "))
multiple=[]
for i in range(1,length+1):
    multiple.append(nb*i)
print(multiple)

#Challenge2 
myString=str(input("Enter a string with duplicate letter: "))
newString=""
for i in range(len(myString)-1):
    if(myString[i]!=myString[i + 1]):
        newString+=myString[i]
newString += myString[-1]    
print(newString)
    
