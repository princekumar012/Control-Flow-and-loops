'''


For Loops in Python

What are For Loops?
 . For loops are used to iterate over a sequence (e.g., list, string, range).
 . They execute a block of code repeatedly for each item in the sequence.


What is loop ?

Loop in python is used excute a block of code repeatedly until a particular condition is met or the given sequence is compeleted.

python has two type of loops.
  1. for loop
  2. while loop


  syntax of for loop..
        for (variable) in sequence:
            code to excute

            e.g., 
'''

'''
1*10=10
2*10=20
3*10=30
4*10=
5*10=
6*10=
7*10=
8*10=
9*10=
10*10=
'''

for i in range(1,10,2):
    print(i)

for i in range(1,100,3):
    print(f"numbers are: {i}")

for i in range(1,20):
    if i<=10:
        print(i)
    else:
        break

for i in range(1,20):
    if i==11:
        break
    print(i)

for i in range(1,20):
    if i==5:
        continue
    print(i)

'''
2. Write a program to print all even numbers between 1 and 50.
3. Write a program to print all odd numbers between 1 and 30.
4. Write a program to take a number from the user and print its multiplication table.
5. Write a program to calculate the sum of numbers from 1 to 100.
6. Write a program to take 5 numbers from the user and calculate their total sum.
7. Write a program to print each character of a string entered by the user.
8. Write a program to find the factorial of a number entered by the user.
9. Write a program to count the number of vowels in a string entered by the user.
10. Write a program to print the reverse counting from 50 to 1 using a for loop.

'''

for i in range(2,50):
    if i%2==0:
        print(f"Even number are: {i}")

for i in range(2,50):
    if i%2!=0:
        print(f"Odd number are: {i}")


table = int(input("Enter a Number: "))

for i in range(1,11):
    print(table*i)
'''
10 * 1 =10
10 * 2 =20
10 * 3= 30 
10 * 4= 40

'''


table = float(input("Enter a Number"))

for tables in range(1,11):
    print(f"{table} x {tables} = {table*tables}")