#Task 1
"""
  - Create a function that would swap the value of x and y using only x and y as variables.
  - x and y must be numeric.
  - Return -1 if x and y is not numeric, and
  - print the swapped values if both x and y are numeric.
"""
def swap(x, y):
 if isinstance(x,(int,float,complex)) != True: #Check if x is numeric
  return(-1)
 elif isinstance(y,(int,float,complex)) != True: #Check if y is numeric
  return(-1)
 else:
  temp = x #set temporary tab to store x value
  x = y    #transfer value from y to x
  y = temp #transfer value from temp tab to y
  print(x,y)
 return
 
# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17

swap("Apple",10)
swap(9,-17)
