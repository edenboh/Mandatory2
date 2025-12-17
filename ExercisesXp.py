#ex1
my_fav_numbers={3, 7, 21, 42, 84}
my_fav_numbers.add(99)
my_fav_numbers.add(4)
my_fav_numbers.remove(4)
friend_fav_numbers={1, 2,3, 5, 8, 13}
our_fav_numbers=my_fav_numbers.union(friend_fav_numbers)
print(our_fav_numbers)

#ex2
myTuple=(1, 2, 3, 4, 5)
#we can't add, change or remove elements directly.

#ex3
basket = ["Banana", "Apples", "Oranges", "Blueberries"]
basket.remove("Banana")
basket.remove("Blueberries")
basket.append("Kiwi")
basket.insert(0, "Apples")
print(basket.count("Apples"))
basket.clear()
print(basket)

#ex4
# A float is a floating-point number, which means it is a number that has a decimal place
#An integer is a number without a decimal point.
myList=[]
v1=1.5
while v1<=5:
    myList.append(v1)
    v1+=0.5
print(myList)

#ex5
for i in range(1,21):
    print(i)
for i in range(1,21):
    if i%2==0:
        print(i)

#ex6
name=input("Enter your name: ")
while True:
    if(name.isdigit() or len(name)<3):
        name=input("Invalid input. Please enter a valid name: ")
    else:
        print("thank you")
        break

#ex7
fruits=input("Enter your favorite fruits separated by space: ")
fruits_list=fruits.split(" ")
fruit=input("Enter a fruit: ")  
if(fruit in fruits_list):
    print("You chose one of your favorite fruits! Enjoy!")
else:
    print("You chose a new fruit. I hope you enjoy it!")

#ex8
toppings=[]
price=10
topping=input("Enter a pizza topping (or 'quit' to finish): ")
while topping.lower()!='quit':
    price+=2.5
    toppings.append(topping)
    print("Adding "+topping+" to your pizza.")
    topping=input("Enter a pizza topping (or 'quit' to finish): ")
print("Your final price is: $"+str(price)+"with the following toppings: "+", ".join(toppings))

#ex9
ages=input("Enter the ages of the family members who wants to see the movie separated by space: ")
agesList=ages.split(" ")
priceTotal=0
for age in agesList:
    if(int(age)<3):
        print("+0")
        priceTotal+=0
    elif(int(age)>=3 and int(age)<=12):
        print("+10")
        priceTotal+=10
    else:
        print("+15")
        priceTotal+=15
print("The total price for the family is: $"+str(priceTotal))
 
