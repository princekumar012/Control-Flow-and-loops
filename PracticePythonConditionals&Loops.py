'''
1. If-Else Conditional Statements
    1. Write a program that asks the user for a number and prints whether it is positive, negative, or zero.
    2. Create a program that checks if a person is eligible to vote (age >= 18).
    3. Write a program that takes a number from the user and prints "Even" if it is even, otherwise "Odd".

'''

num = int(input("Enter a Number: "))

if num>0:
    print(f"{num} is a positive Number")
elif num<0:
    print(f"{num} is Negative Number")
elif num==0:
    print("Zero")
else:
    print("wrong input")

# Answer 2

age = int(input("Enter your age: "))

if age>=18:
    print("You are eligiable to Vote")
else :
    print("you are Not eligiable to Vote ")

# Answer 3

num = int(input("Enter a number: "))

if num%2==0:
    print(f"{num} is a even number")
else:
    print(f"{num} is odd number")
