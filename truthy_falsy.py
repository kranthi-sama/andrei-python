# 1. Falsy (False-like) Values
# In Python, values that represent "emptiness", "zero", or "nothing" are evaluated as False.

# There are only a few falsy values in Python:

# None
# False
# Zero in any numeric type: 0, 0.0, 0j
# Empty sequences/collections:
# "" (empty string)
# [] (empty list)
# () (empty tuple)
# {} (empty dictionary)
# set() (empty set)


# 2. Truthy (True-like) Values
# Everything else in Python is considered truthy. If a value is not on the falsy list above, it will evaluate to True.

# Some examples:

# Non-zero numbers: 1, -5, 3.14
# Non-empty strings: "hello", " " (even a single space is truthy because the string is not empty!)
# Non-empty collections: [1, 2], {'a': 1}


# Example: Checking if a list is not empty
# Non-Pythonic (redundant):
# python
# my_list = [1, 2, 3]
# if len(my_list) > 0:
#     print("The list has items!")
# Pythonic (using truthy/falsy):
# python
# my_list = [1, 2, 3]
# # Because non-empty lists are truthy, this condition passes!
# if my_list:
#     print("The list has items!")