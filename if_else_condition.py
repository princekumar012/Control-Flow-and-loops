'''
If-Else Conditional Statements

    . If-Else Conditional Statements

 1. What are Conditional Statements?

Conditional statements allow you to execute code based on certain conditions.
Python uses if, elif, and else for decision-making.
'''

age = 12

if age>18:
    print("your can drive")
    print("thank you")

print("End of program")  


age = int(input("Enter your age: "))

if age>18:
    print("You can drive")
elif  age==18:
    print("lets schedule an interview")
else:
    print(" you cannot drive")

'''
if condition1:
    # Code to execute if condition1 is True
elif condition2:
    # Code to execute if condition2 is True
else:
    # Code to execute if all conditions are False
'''