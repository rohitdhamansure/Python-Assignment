# Q.3) What does the id() function return?
# The id() function returns the unique identity of an object as an integer.
# - It represents the memory location.
# - Sometimes two variables holding the same value may have the same ID.
# - Sometimes they may have different IDs.
# Example:
a = 10
b = 10
# Both variables hold the same value, and their IDs may also be the same.

print(id(a))
print(id(b))

a = [10]
b = [10]

# Both variables hold the same value, but the id() function returns different values.
print(id(a))
print(id(b))
