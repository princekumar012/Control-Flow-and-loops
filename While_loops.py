'''
While Loops in Python

What are While Loops?
 . While loops execute a block of code as long as a condition is True.
 . They are useful when the number of iterations is not known in advance.

'''

# while condition:
    # Code to execute while condition is True

i = 1
while i<6:
    print(i)
    i = i + 1


'''
Infinite Loops:
  . Be careful to avoid infinite loops by ensuring the condition eventually becomes False.
 . Example of an infinite loop:


 while True:
    print("This will run forever!")

infinity loop

i = 1
while True:
    print(i)
    i = i + 1
'''

total = 0
'''
for i in range(1,101):
    total = total + i
    print(f"{i} + {total} = {total}")
print(f"Total sum : {total}")
'''
'''
total = 0
for i in range (5):
    num1 = int(input("Enter a Number: "))
    total = total + num1
print(total)
'''
'''
name = input("Enter a letter: ")

for i in name:
    print(i)
''' 
'''
num = int(input("Enter a number: "))

fact = 1

for i in range(1,num+1):
    fact = fact*i
print(f"factorial is: {fact}")
'''
'''
num = input("Enter a word: ")
count = 0
for i in num:
    if i.lower() in "aeiou":
        count+1 # shortcut for (count = count + 1)
print(count)

'''


for i in range(50,0,-1):
    print(i)


while loop:
# Syntax

#while (condition):
    #(code to execute)

# print numbers from 1 to 10

 i = 1
 while(i<=10):
     print(i)
     i+=1        # i = i+1


# find the product of all digits of a number.

num = int(input(" Enter the number you want to find product of: "))
product = 1
while num>0:
    digit = num%10
    product=product*digit
    num = num// 10
    print(product)


# Check whether a given number is palinderne

v = int(input("Enter a number if you want to check palindrome syndrome: "))

og=v
rev = 0
while v>0:
    digit =v%10
    rev=rev*10+digit
    v=v//10
if (og==rev) and (og>10):
    print("This is palindrome")
else:
    print("not palindrome")



print("\tlogin system")
passs = "admin123"
check = 0
while check<3:
    l = input("enter your password: ")
    if (l==passs):
        print("login succesfully: ")
        break
    else:
        print("wroung password")
        check+=1
if(check==3):
    print("account block hehe ")



# Create a ATM menu using a loop ( Check deposit m balance withdraw and exit)

balance = 15000
while True:
    print("press 1 to check balance")
    print("press 2 for deposit")
    print("press 3 to withdraw")
    print("press 0 to exit")

    choice = int(input("Enter your choice: "))

    if choice==1:
        print(f"Your balance is:{balance} ")
    elif choice==2:
        amount = int(input("Enter the deposit amount: "))
        if amount>0:
            balance+=amount
            print("Deposit successfully")
    elif choice==3:
        withdraw = int(input("Enter withdraw amount: "))
        if withdraw<=0:
            print("Invalid amount: ")
        elif withdraw>balance:
            print("Insufficient amount")
        elif balance<withdraw:
            print("Insuffucent successfully")
    else:
        balance-withdraw
        print("withdraw sucessfull")

    
               


