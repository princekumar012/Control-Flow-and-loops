'''
Break, Continue, and Pass Statements

Break, Continue, and Pass Statements
Break
  . The break statement is used to exit a loop prematurely.
  . Example:
'''

for i in range(0,21):
    print(i)  # Output : 0, 1, 2, 3.....11        
    if i==11:
        break # Cancel the execution of this loop now.

'''
Continue
  . The continue statement skips the rest of the code in the current iteration and moves to the next iteration.

  . Examples:

'''

for i in range (1,11):
    if i==5:
        continue  # Continue  the loop for the next iteration here itself.
    print(i)



'''
Pass
    . The pass statement is a placeholder that does nothing. It is used when syntax requires a statement but no action is needed.

    . Example:

'''

i = 3

if i == 32:
    pass # do nothing. sometime we write code later then we just give pass function.
print("End of program")



"""
Summary
    . Use if, elif, and else for decision-making.
    . Use match-case for pattern matching (Python 3.10+).
    . Use for loops to iterate over sequences and while loops for repeated execution based on a condition.
    . Control loop execution with break, continue, and pass.
"""