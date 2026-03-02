"""
Task 1
- Create a function that reverses a given string (s).
- s must be a string.
- Return the reversed string.
"""

def string_reverse(s):        
 if (type(s)) != str:        #Check if function is a string
  print("s is not a string") 
  return
 else:
  x = s[::-1]                #reverse function for string       
 return x                    #Return reverse string

# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
# - "Python"

x = string_reverse("Hello World") #involve string reverse
print(x)

y = string_reverse("Python")      #involve string reverse    
print(y)