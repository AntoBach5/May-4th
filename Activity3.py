import array as arr

#Create an array
array1 = arr.array('H', [1, 2, 2, 3, 4, 5])
print(str(array1))
#Count number of occurrences of 2 in the array.

print(str(array1.count(2)))
#By using "count" function we can count the number of occurances of that value.

#Reverse the array.
array1.reverse()
print(str(array1))

array1.insert(1, 4)
print(str(array1))
#Position = 1 and value = 4.

array1.append(6)
print(str(array1))
#This adds the value at the end of the array.

print(array1[0])
#Prints the value in the index positioned entered in the brackets.