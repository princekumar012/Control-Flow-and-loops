'''
Match Case Statements in Python

What is Match-Case?
 . Match-case is a new feature introduced in Python 3.10 for pattern matching.
 . It simplifies complex conditional logic


match value:
    case pattern1:
        # Code to execute if value matches pattern1
    case pattern2:
        # Code to execute if value matches pattern2
    case _:
        # Default case (if no patterns match)

'''

a = int(input("Enter a lucky number: "))

match a:
    case 1:
        print("You won a charge")
    case 3:
        print("You won $3 ")
    case 6:
        print("You won a camera")
    case _:
        print("Better luck next time")
        
        
'''
match statement in python is used too check a variable against mul. values and excute the code for matching values.

It work similarly to the switch case statement in other programming language 


syntax of match statement.

match (variable):
    case (value 1 ):
        (code excute)
    case (value 2):
        (code excute)
    case (value 3):
        (code excute)
    case _:
        (code excute)
'''

# select the days using number
 
day = int(input("Enter a number:  "))

# we are using match case.
match day:
    case 1:
        print(" Mon")
    case 2:
        print("Tue")
    case 3:
        print("wed")
    case 4:
        print("Thur")
    case 5:
        print("Fri")
    case 6:
        print("Sat")
    case 7:
        print("fun day")
    case _:
        print("Invaild day \nbyye byyee...")    



# make a calculator

a = int(input("Enter first number: "))
b = int(input("Enter sec number: "))
op = input("Select oprater:(+,-,*,/) ")

match op:
    case "+":
        print(f"Add :{a+b}")
    case "-":
        print(f"subtract: {a-b}")
    case "*":
        print(f"multi: {a*b}")
    case "/":
        if b!=0:
            print(f"div: {a/b}")
        else:
            print("Zero can't be div")
    case _:
        print("Invaild input byyee")


v = input("Enter a vowel: ").lower()

match (v):
    case"a" | "aeiou":
        print("It is a vowel")
    case _:
        print("It is consonant ")


# banking quesion

balance = 15000
choice = int(input("\n Press 1. to check bank balance: \n Press 2. for deposite: \n Press 3 to withdraw: \n Press 4 byee jao yaha se: "))

match choice:
    case 1 :
        print (f"Your balance is: {balance}")
    case 2 :
        amt = int(input("Enter the deposite AMT: "))
        balance=balance+amt
        print("Amount Deposite sucessfully!")
        print(f"Your new balance is {balance}")
    case 3:
        amt= int(input("Enter the amount to withdraw: "))
        if amt<=balance:
            balance-=amt
            print("Withdraw sucessFully")
            print(f"Your new balance is {balance}")
        else :
            print("Insufficient balance")
    case 4:
        print("Thanks visit agian!")
    case _:
        print("Invalid choice")
