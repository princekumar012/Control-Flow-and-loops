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