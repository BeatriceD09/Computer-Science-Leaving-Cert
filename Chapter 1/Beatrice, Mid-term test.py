#Question 16

#(a)(i)
from random import choice

fruits = ["apples", "cherry", "orange"]

random_fruit_1 = choice(fruits)

print("Random Fruit 1:", random_fruit_1)

#(a)(ii)
random_fruit_2 = choice(fruits)
print("Random Fruit 2:", random_fruit_2)

random_fruit_3 = choice(fruits)
print("Random Fruit 3:", random_fruit_3)

print()

#(a)(iii)
if random_fruit_1 == "cherry":
    print("First fruit is cherry")

#(a)(iv)
if random_fruit_1 == random_fruit_2:
    print("First pair match")
    
#(a)(v)
if random_fruit_1 and random_fruit_2 == "cherry":
    print("First pair are cherries")

#(a)(vi)
if random_fruit_1 == random_fruit_2 or random_fruit_3:
    print("Matching pair")
     
elif random_fruit_2 == random_fruit_1 or random_fruit_3:
    print("Matching pair")

print()

#(a)(viii)
for i in range(100):
    from random import choice
    



#(b)(i)
fruits = ["apples", "cherry", "orange"]
print("The initial list of fruits is:")
print(fruits)



#(b)(ii)
fruits = ["apples", "cherry", "orange"]
new_fruit = (input("Enter an additional fruit: "))
fruits.append(new_fruit)
print(fruits)

print()

#(b)(iii)
print("The list of four fruits is:")
print(fruits)

user_winner = input("Nominate your winning fruit: ")

while user_winner != fruits:
    print("Error: your fruit is not on the list, try again!")
