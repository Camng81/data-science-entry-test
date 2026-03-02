# Task 1
"""
- Create a function that searches for all occurrences of a value (find_val) in a given list (lst) and replaces them with another value (replace_val).
- lst must be a list.
- Return the modified list.
"""

def find_and_replace(lst, find_val, replace_val):
 if (type(lst)) != list: #Ensure lst is a list
  return
 else:
  i = 0
  while i < len(lst): 
   if lst[i] == find_val: #verify value in list is similar to find_val
    lst[i] = replace_val #swap value in list with find_val if value matches find_val
   i = i+1 #iterative loop
 return lst #return modified list

# Task 2
# Invoke the function "find_and_replace" using the following scenarios:
# - [1, 2, 3, 4, 2, 2], 2, 5
# - ["apple", "banana", "apple"], "apple", "orange"

x = find_and_replace([1,2,3,4,2,2],2,5)
print(x)

y = find_and_replace(["apple","banana","apple"],"apple","orange")
print(y)
