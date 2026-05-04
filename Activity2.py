set_A = {1, 2, 3}
set_B = {3, 4, 5}
print(set_A.intersection(set_B))
#The intersection of two sets is the set of elements that are common to both sets. In this case, the common element is 3.

print(set_A.union(set_B))
#The union takes both sets values, deleting the duplicates.

print(set_A.difference(set_B))
#Prints set_A removing the common value with set_B.

print(set_B.difference(set_A))
#Prints set_B removing the common value with set_A.

print(set_A.symmetric_difference(set_B))
#Will print all values in both sets excluding the common one.

print(set_B.symmetric_difference(set_A))
#Same result as Sets allways return ordered values.