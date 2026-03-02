"""
Task 1
- Create a function that updates a dictionary (dct) with a new key-value pair.
- If the key already exists in dct, print the original value, then update its value.
- Return the updated dictionary.
"""
def update_dictionary(dct, key, value):
 if key in dct:
  print("original value is", dct) #print original value in dct
  dct[key] = value                #update values in the dct
  print("update value is", dct)   #print updated value in dct
  return(dct)
 else:
  print("key does not exist in dictionary") #return when key does not exist in dct
 return

# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
# - {}, "name", "Alice"
# - {"age": 25}, "age", 26

update_dictionary({},"name","Alice")
update_dictionary({"age": 25}, "age", 26)


