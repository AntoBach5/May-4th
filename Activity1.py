set1 = {1, 2, True, 4.1, "Hello"}
print(set1)
#In sets, no boolean values are allowed.

set2 = {1, 1, 2, 2, 2, 3, 4, 5, 4}
print(set2)
#Set cannot have duplicates values.

set3 = set([1, 2, 3, 2])
print(set3)
#We can make a SET from a LIST. The duplicates will be removed.

set4 = {1, 2, 3.14, "hello"}
set4.pop()
print(set4)
#Pop function removes the FIRST element of a set. Since sets are unordered, it removes the smallest element.