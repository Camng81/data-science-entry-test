"""
Task 1
- Create a function to check if the number (num) is divisible by another number (divisor).
- Both num and divisor must be numeric.
- Return True if num is divisible by divisor, False otherwise.
"""

def check_divisibility(num, divisor):
 if (type(num)) != int:                  #Confirm 1st number is integer
  print("numerator is not an integer")
  return
 elif (type(divisor)) != int:            #Confirm 2nd number is integer 
  print("divisor is not an integer")
  return
 elif num%divisor == 0:          #Check 1st number divisible by 2nd
  return True
 elif num%divisor != 0:          #Confirm 1st number not divisible by 2nd
  return False

# Task 2
# Invoke the function "check_divisibility" using the following scenarios:
# - 10, 2
# - 7, 3

x = check_divisibility(10,2) #Invoke the function "check_divisibility"
print(x)

y = check_divisibility(7,3)  #Invoke the function "check_divisibility"
print(y)